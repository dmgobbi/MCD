"""Piloto reproduzível do funil do notebook 03, sem modificar os notebooks.

Execute com o Python de MCD/.venv; consulte README.md nesta pasta.
"""
import argparse
import ast
import contextlib
import csv
import hashlib
import io
import json
from pathlib import Path
import platform
import sys
import time

import numpy as np
import scipy
from scipy.optimize import differential_evolution

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "03_quique_alvo_trajeto.ipynb"


def carregar_modelo():
    """Executa somente definições e cenário; omite buscas e renderização."""
    notebook = json.loads(SOURCE.read_text())
    ns = {"__name__": "modelo_notebook"}
    cells = [3, 5, 9, 11, 13, 24, 26]
    with contextlib.redirect_stdout(io.StringIO()):
        for index in cells:
            source = "".join(notebook["cells"][index]["source"])
            exec(compile(source, f"{SOURCE.name}:cell{index}", "exec"), ns)
    # Lê os limites originais sem disparar a otimização da célula 28.
    tree = ast.parse("".join(notebook["cells"][28]["source"]))
    assignment = next(node for node in tree.body if isinstance(node, ast.Assign)
                      and any(isinstance(t, ast.Name) and t.id == "bounds_v2"
                              for t in node.targets))
    exec(compile(ast.Module(body=[assignment], type_ignores=[]), str(SOURCE), "exec"), ns)
    return ns, cells


def avaliar(ns, params, dt):
    res = ns["simulate_stroke_v2"](params, dt=dt)
    net, landing = res["net_yz"], res["landing_xy"]
    d2 = float(np.linalg.norm(net - ns["P2"][1:])) if net is not None else None
    d3 = float(np.linalg.norm(landing - ns["P3"])) if landing is not None else None
    on_table = bool(landing is not None and ns["NET_X"] < landing[0] < ns["TABLE_LENGTH"]
                    and abs(landing[1]) <= ns["TABLE_WIDTH"] / 2)
    # Folga física da parte inferior da bola, além da folga de centro original.
    clear = float(res["net_clear"] - ns["R_BALL"])
    over_table_net = bool(net is not None and abs(net[0]) <= ns["TABLE_WIDTH"] / 2)
    success = bool(res["crossed_net"] and res["bounced2"] and on_table and over_table_net
                   and clear >= ns["NET_MARGIN"]
                   and d2 <= ns["T2"] and d3 <= ns["T3"])
    return dict(d2_m=d2, d3_m=d3, clearance_bottom_m=clear,
                landing_xy=landing.tolist() if landing is not None else None,
                net_yz=net.tolist() if net is not None else None,
                on_table=on_table, success=success,
                speed_in_m_s=float(res["in_speed"]), speed_out_m_s=float(res["out_speed"]))


class Viavel(Exception):
    def __init__(self, params):
        self.params = np.array(params, copy=True)


def buscar(ns, seed, policy, maxiter, popsize, dt):
    evaluations, first_feasible = 0, None

    def objective(params):
        nonlocal evaluations, first_feasible
        evaluations += 1
        # Custo e física preservados. O critério de aceitação é mais estrito.
        cost = ns["cost_function_v2"](params, dt=dt, early_stop=False)
        diag = avaliar(ns, params, dt)
        if diag["success"]:
            if first_feasible is None:
                first_feasible = evaluations
            if policy == "primeira_viavel":
                raise Viavel(params)
        return cost

    start = time.perf_counter()
    try:
        result = differential_evolution(
            objective, ns["bounds_v2"], seed=seed, maxiter=maxiter,
            popsize=popsize, tol=0, atol=0, polish=False)
        params, reason = result.x, str(result.message)
    except Viavel as feasible:
        params, reason = feasible.params, "primeira solução viável na malha de busca"
    elapsed = time.perf_counter() - start
    return dict(seed=seed, policy=policy, evaluations=evaluations,
                first_feasible_eval=first_feasible, elapsed_s=elapsed,
                termination=reason, params=params.tolist(),
                search=avaliar(ns, params, dt),
                fine=avaliar(ns, params, 0.0002))


def verificacoes(ns):
    """Verificação independente de atitude e auditoria das hipóteses de contato."""
    from scipy.integrate import solve_ivp
    q0 = ns["qnorm"](np.array([0.7, 0.1, -0.3, 0.6]))
    w = np.array([1.3, -2.7, 4.1])
    q1 = ns["rkmk4_quaternion_step"](q0, lambda t, q: w, 0, 0.017)
    exact = ns["qmul"](ns["exp_q"](0.5 * w * 0.017), q0)
    constant_error = float(np.max(np.abs(q1 - exact)))
    assert constant_error < 1e-12

    def omega(t, q):
        return np.array([np.sin(t), 1 + t, np.cos(2*t)])

    def derivative(t, q):
        return 0.5 * ns["qmul"](np.array([0., *omega(t, q)]), q)

    ref = solve_ivp(derivative, [0, 1], q0, method="DOP853", rtol=1e-12, atol=1e-14).y[:, -1]
    rows = []
    for h in [0.1, 0.05, 0.025, 0.0125]:
        q = q0.copy()
        for k in range(round(1/h)):
            q = ns["rkmk4_quaternion_step"](q, omega, k*h, h)
        delta = ns["qmul"](q, ns["qconj"](ns["qnorm"](ref)))
        error = float(2 * np.arctan2(np.linalg.norm(delta[1:]), abs(delta[0])))
        rows.append(dict(h_s=h, angular_error_rad=error, norm_error=float(abs(np.linalg.norm(q)-1))))
    assert rows[-1]["angular_error_rad"] < rows[0]["angular_error_rad"] / 100

    # Impacto tangencial em superfície parada, com spin inicial nulo.
    # Esta comparação evidencia que v1 e v2 são mapas diferentes.
    q, zero = np.array([1., 0, 0, 0]), np.zeros(3)
    v, model = np.array([1., 0, -1.]), ns["RACKET_MODEL"]
    old = ns["contact_forward_map"](q, zero, zero, zero, v, zero, model)
    new = ns["contact_forward_map_v2"](q, zero, zero, zero, np.array([0., 0, -1.]), v, zero, model)
    return dict(constant_spin_max_error=constant_error, variable_spin=rows,
                stationary_contact=dict(input_velocity=v.tolist(),
                                        v1_velocity=old[0].tolist(), v2_velocity=new[0].tolist(),
                                        v1_spin=old[1].tolist(), v2_spin=new[1].tolist()))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--saida", type=Path, required=True, help="Diretório novo para os resultados")
    parser.add_argument("--sementes", type=int, nargs="+", default=[0, 1, 2])
    parser.add_argument("--maxiter", type=int, default=9)
    parser.add_argument("--popsize", type=int, default=5)
    parser.add_argument("--t2", type=float, default=0.10)
    parser.add_argument("--t3", type=float, default=0.12)
    args = parser.parse_args()
    if args.maxiter < 0 or args.popsize < 1 or min(args.t2, args.t3) <= 0:
        parser.error("Orçamento inválido ou tolerâncias não positivas")
    args.saida.mkdir(parents=True, exist_ok=False)
    ns, cells = carregar_modelo()
    ns["T2"], ns["T3"] = args.t2, args.t3
    checks = verificacoes(ns)
    (args.saida / "verificacoes.json").write_text(json.dumps(checks, indent=2) + "\n")
    manifest = dict(source=str(SOURCE.relative_to(ROOT)),
                    source_sha256=hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
                    runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                    executed_cells=cells, bounds=ns["bounds_v2"],
                    python=sys.version, executable=sys.executable, platform=platform.platform(),
                    numpy=np.__version__, scipy=scipy.__version__,
                    config=vars(args) | {"saida": str(args.saida)},
                    dt_search=0.003, dt_fine=0.0002,
                    target=ns["P3"].tolist(), portal_net=ns["P2"].tolist(),
                    contact=ns["p_contact"].tolist(),
                    note="Piloto sintético, mesmo mapa v2; não valida física ou robô. "
                         "Cada chamada do objetivo simula duas vezes para obter diagnósticos; "
                         "elapsed_s inclui esse custo, evaluations conta chamadas do objetivo.")
    (args.saida / "manifesto.json").write_text(json.dumps(manifest, indent=2) + "\n")
    runs = []
    for seed in args.sementes:
        for policy in ["primeira_viavel", "orcamento_completo"]:
            run = buscar(ns, seed, policy, args.maxiter, args.popsize, 0.003)
            runs.append(run)
            with (args.saida / "execucoes.jsonl").open("a") as stream:
                stream.write(json.dumps(run) + "\n")
            print(f"seed={seed} {policy}: n={run['evaluations']} "
                  f"sucesso_fino={run['fine']['success']} tempo={run['elapsed_s']:.1f}s", flush=True)
    rows = []
    for run in runs:
        for dt in [0.003, 0.0015, 0.00075, 0.0004, 0.0002]:
            diag = avaliar(ns, run["params"], dt)
            rows.append(dict(seed=run["seed"], policy=run["policy"], dt_s=dt,
                             **{k: v for k, v in diag.items() if k not in ["net_yz", "landing_xy"]}))
    with (args.saida / "convergencia.csv").open("w") as stream:
        writer = csv.DictWriter(stream, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    main()
