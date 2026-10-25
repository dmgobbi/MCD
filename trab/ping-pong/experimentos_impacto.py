"""Variações controladas no impacto do notebook 01; não simula uma jogada legal."""
import argparse
import contextlib
import hashlib
import io
import json
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--saida", type=Path, required=True)
    args = parser.parse_args()
    source = ROOT / "01_quique_topspin.ipynb"
    notebook = json.loads(source.read_text())
    ns = {"__name__": "modelo_impacto"}
    cells = [3, 5, 10, 12, 16, 17]
    with contextlib.redirect_stdout(io.StringIO()):
        for index in cells:
            exec(compile("".join(notebook["cells"][index]["source"]),
                         f"{source.name}:cell{index}", "exec"), ns)
    q, v, d = ns["q_contact_r"], ns["v_contact_r"], ns["d_local"]
    vin, win = ns["v_b1_actual"], ns["omega_b1_actual"]
    normal = ns["qrotate"](q, np.array([0., 0, 1.]))
    model = ns["RebutModel"](e_R=0.85, k_pv=0.6, k_pomega=0.6)
    cases = [
        ("base", win, 7., d),
        ("backspin_no_contato", np.array([0., -250., 0.]), 7., d),
        ("sidespin_no_contato", np.array([0., 0., 400.]), 7., d),
        ("spin_alinhado_ao_voo", 300*vin/np.linalg.norm(vin), 7., d),
        ("spin_alinhado_a_normal", 300*normal, 7., d),
        ("punho_0", win, 0., d),
        ("punho_14", win, 14., d),
        ("braco_zero_punho_0", win, 0., np.zeros(3)),
        ("braco_zero_punho_14", win, 14., np.zeros(3)),
    ]
    rows = []
    for name, spin, wrist, lever in cases:
        out = ns["contact_forward_map"](q, v, np.array([0., 0., wrist]), lever, vin, spin, model)
        vout, wout = out[:2]
        rows.append(dict(case=name, spin_in=spin.tolist(), wrist_rad_s=wrist,
                         lever_local_m=lever.tolist(), velocity_out=vout.tolist(), spin_out=wout.tolist(),
                         normal_spin_change=float(np.dot(wout-spin, normal)),
                         screw_in=float(np.dot(spin, vin/np.linalg.norm(vin))),
                         screw_out=float(np.dot(wout, vout/np.linalg.norm(vout)))))
    # Sem braço de alavanca, o termo omega_raquete x d é nulo.
    assert np.allclose(rows[-1]["spin_out"], rows[-2]["spin_out"])
    assert np.allclose(rows[-1]["velocity_out"], rows[-2]["velocity_out"])
    assert max(abs(row["normal_spin_change"]) for row in rows) < 1e-10
    args.saida.mkdir(parents=True, exist_ok=False)
    data = dict(source=source.name, source_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),
                runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                executed_cells=cells, numpy=np.__version__, input_velocity=vin.tolist(),
                racket_quaternion=q.tolist(), racket_velocity=v.tolist(),
                model=dict(e_R=0.85, k_pv=0.6, k_pomega=0.6),
                note="Spin variado no instante do impacto com velocidade de entrada fixa; "
                     "não reproduz chop completo nem a variação durante o voo de chegada.", cases=rows)
    (args.saida / "impactos.json").write_text(json.dumps(data, indent=2) + "\n")
    print(f"{len(rows)} impactos calculados; invariância normal e braço nulo verificados.")


if __name__ == "__main__":
    main()
