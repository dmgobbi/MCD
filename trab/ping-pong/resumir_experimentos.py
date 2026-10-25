"""Resume diretórios do piloto e exporta figura; não descarta buscas sem sucesso."""
import argparse
import csv
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("diretorios", type=Path, nargs="+")
    parser.add_argument("--saida", type=Path, required=True)
    args = parser.parse_args()
    groups, checks, hashes = [], [], set()
    for directory in args.diretorios:
        manifest = json.loads((directory / "manifesto.json").read_text())
        hashes.add((manifest["source_sha256"], manifest["runner_sha256"]))
        runs = [json.loads(line) for line in (directory / "execucoes.jsonl").read_text().splitlines()]
        if len(runs) != 2 * len(manifest["config"]["sementes"]):
            raise ValueError(f"Execução incompleta: {directory}")
        # O prefixo das duas buscas pareadas deve encontrar o mesmo primeiro viável.
        for seed in manifest["config"]["sementes"]:
            paired = [r for r in runs if r["seed"] == seed]
            assert len(paired) == 2
            assert paired[0]["first_feasible_eval"] == paired[1]["first_feasible_eval"]
        t2, t3 = manifest["config"]["t2"], manifest["config"]["t3"]
        for policy in ["primeira_viavel", "orcamento_completo"]:
            subset = [r for r in runs if r["policy"] == policy]
            row = dict(t2_m=t2, t3_m=t3, policy=policy, n=len(subset),
                       successes_fine=sum(r["fine"]["success"] for r in subset),
                       classification_changes=sum(r["search"]["success"] != r["fine"]["success"] for r in subset))
            for name, values in [
                ("evaluations", [r["evaluations"] for r in subset]),
                ("elapsed_s", [r["elapsed_s"] for r in subset]),
                ("d2_cm", [100*r["fine"]["d2_m"] if r["fine"]["d2_m"] is not None else np.nan for r in subset]),
                ("d3_cm", [100*r["fine"]["d3_m"] if r["fine"]["d3_m"] is not None else np.nan for r in subset]),
            ]:
                # Ausências ficam explícitas; não calcular média só sobre os sucessos.
                row[f"{name}_median"] = float(np.median(values))
                row[f"{name}_q25"] = float(np.quantile(values, 0.25))
                row[f"{name}_q75"] = float(np.quantile(values, 0.75))
            groups.append(row)
        with (directory / "convergencia.csv").open() as stream:
            rows = list(csv.DictReader(stream))
        max_delta = 0.0
        for run in runs:
            sample = [r for r in rows if int(r["seed"]) == run["seed"] and r["policy"] == run["policy"]]
            fine = next(r for r in sample if float(r["dt_s"]) == 0.0002)
            for r in sample:
                for key in ["d2_m", "d3_m", "clearance_bottom_m"]:
                    if r[key] and fine[key]:
                        max_delta = max(max_delta, abs(float(r[key])-float(fine[key])))
        checks.append(dict(directory=directory.name, max_diagnostic_change_m=max_delta))
    if len(hashes) != 1:
        raise ValueError("Fontes diferentes: não agregar sem revisão")
    args.saida.mkdir(parents=True, exist_ok=False)
    groups.sort(key=lambda row: (row["t2_m"], row["policy"]))
    with (args.saida / "resumo.csv").open("w") as stream:
        writer = csv.DictWriter(stream, fieldnames=groups[0].keys())
        writer.writeheader()
        writer.writerows(groups)
    (args.saida / "sensibilidade.json").write_text(json.dumps(checks, indent=2) + "\n")
    fig, axes = plt.subplots(1, 2, figsize=(10, 4), layout="constrained")
    for policy, label in [("primeira_viavel", "Primeira viável"), ("orcamento_completo", "Orçamento completo")]:
        subset = [r for r in groups if r["policy"] == policy]
        x = np.arange(len(subset))
        for ax, metric in zip(axes, ["evaluations", "d3_cm"]):
            y = np.array([r[f"{metric}_median"] for r in subset])
            lo = np.array([r[f"{metric}_q25"] for r in subset])
            hi = np.array([r[f"{metric}_q75"] for r in subset])
            ax.errorbar(x, y, yerr=[y-lo, hi-y], marker="o", capsize=4, label=label)
            ax.set_xticks(x, [f"({100*r['t2_m']:.0f}, {100*r['t3_m']:.0f})" for r in subset])
            ax.set_xlabel("Tolerâncias (rede, alvo), em cm")
            ax.grid(alpha=0.2)
    axes[0].set_ylabel("Avaliações do objetivo")
    axes[1].set_ylabel("Erro de pouso na malha fina (cm)")
    axes[0].legend()
    fig.suptitle("Piloto sintético: mediana e intervalo interquartil")
    fig.savefig(args.saida / "piloto.pdf")
    fig.savefig(args.saida / "piloto.png", dpi=180)
    plt.close(fig)
    print(json.dumps(groups, indent=2))


if __name__ == "__main__":
    main()
