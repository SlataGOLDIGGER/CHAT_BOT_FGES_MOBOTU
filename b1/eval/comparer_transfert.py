"""Compare les réponses de l'adaptateur sous PEFT (entraînement, Kaggle) et sous llama.cpp (poste local).

Usage (serveur lancé avec --adaptateur) :
  python -m b1.eval.comparer_transfert --peft b1/training/donnees/peft_dev20.jsonl
Mesure l'accord sur l'abstention et sur la présence de citations ; sortie : artifacts/b1/transfert.json
"""
import argparse
import json
import pathlib
import re
import sys

from b1.rag.citations import analyser
from b1.rag.client_llm import etat_serveur, generer

RACINE = pathlib.Path(__file__).resolve().parents[2]
EXTRAIT = re.compile(r"^\[S\d+\] ", flags=re.M)


def lire(chemin: pathlib.Path) -> list[dict]:
    return [json.loads(l) for l in chemin.read_text(encoding="utf-8").splitlines() if l.strip()]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--peft", required=True)
    parser.add_argument("--dev", default="b1/training/donnees/sft_dev.jsonl")
    parser.add_argument("--sortie", default="artifacts/b1/transfert.json")
    args = parser.parse_args()
    etat = etat_serveur()
    if not etat["adaptateurs"]:
        sys.exit("ERREUR : relancer le serveur avec --adaptateur")
    prompts = {e["id"]: e for e in lire(RACINE / args.dev)}
    lignes = []
    for p in lire(RACINE / args.peft):
        prompt = prompts[p["id"]]["prompt"]
        nombre = len(EXTRAIT.findall(prompt))
        local = generer(prompt, echelle_lora=1.0)["texte"]
        a, b = analyser(p["texte"], nombre), analyser(local, nombre)
        lignes.append({"id": p["id"], "type": p["type"], "peft": p["texte"], "local": local,
                       "abstention_peft": a["abstention"], "abstention_local": b["abstention"],
                       "cite_peft": bool(a["cites"]), "cite_local": bool(b["cites"]),
                       "identiques": p["texte"].strip() == local.strip()})
    n = len(lignes)
    bilan = {
        "prompts": n,
        "accord_abstention": round(sum(l["abstention_peft"] == l["abstention_local"] for l in lignes) / n, 3),
        "accord_citations": round(sum(l["cite_peft"] == l["cite_local"] for l in lignes) / n, 3),
        "reponses_identiques": sum(l["identiques"] for l in lignes),
        "serveur": etat,
    }
    sortie = RACINE / args.sortie
    sortie.parent.mkdir(parents=True, exist_ok=True)
    sortie.write_text(json.dumps({"bilan": bilan, "detail": lignes}, ensure_ascii=False, indent=2) + "\n",
                      encoding="utf-8")
    print(json.dumps({k: v for k, v in bilan.items() if k != "serveur"}, ensure_ascii=False, indent=2))
    if min(bilan["accord_abstention"], bilan["accord_citations"]) < 0.8:
        print("ATTENTION : accord inférieur à 80 % ; essayer la base Q8_0 (docs/architecture_B1.md, section 5).")


if __name__ == "__main__":
    main()