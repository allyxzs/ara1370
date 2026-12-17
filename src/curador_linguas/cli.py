import argparse, json, sys
from .core import chart_svg, curate, demo_items
from .server import serve

TITLES = {"en": "ARA 1370 — Curator of Indigenous Languages (fictional demo, 2026-12-17)",
          "pt": "ARA 1370 — Curador de Línguas Originárias (demo fictícia, 2026-12-17)",
          "es": "ARA 1370 — Curador de Lenguas Originarias (demo ficticia, 2026-12-17)"}
STATES = {"en": {"ready": "ready", "on_hold": "on hold", "restricted": "restricted"},
          "pt": {"ready": "pronto", "on_hold": "em espera", "restricted": "restrito"},
          "es": {"ready": "listo", "on_hold": "en espera", "restricted": "restringido"}}

def show(summary, lang="en"):
    print(TITLES.get(lang, TITLES["en"]))
    for it in summary["items"]:
        reasons = (" [" + ", ".join(it["reasons"]) + "]") if it["reasons"] else ""
        print(f"- {it['title']:<28} {STATES[lang][it['state']]:<12} metadata {it['completeness_pct']:.1f}%{reasons}")
    b = summary["by_state"]
    print(f"{summary['count']} items · ready {b['ready']} · on hold {b['on_hold']} · "
          f"restricted {b['restricted']} · avg completeness {summary['average_completeness_pct']}%")

def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("--version", "version"):
        print("ara1370 1.0.0"); return 0
    ap = argparse.ArgumentParser(prog="ara1370")
    ap.add_argument("cmd", nargs="?", default="demo",
                    choices=["demo", "curate", "grafico", "serve"])
    ap.add_argument("arg", nargs="?")
    ap.add_argument("--lang", default="en", choices=["en", "pt", "es"])
    a = ap.parse_args(argv)
    if a.cmd == "demo":
        show(curate(demo_items()), a.lang); return 0
    if a.cmd == "curate":
        if not a.arg:
            print("usage: ara1370 curate exemplo/acervo.json", file=sys.stderr); return 2
        with open(a.arg, encoding="utf-8") as f:
            data = json.load(f)
        show(curate(data["items"]), a.lang); return 0
    if a.cmd == "grafico":
        out = a.arg or "assets/grafico.svg"
        with open(out, "w", encoding="utf-8") as f:
            f.write(chart_svg(demo_items()))
        print("wrote", out); return 0
    if a.cmd == "serve":
        serve(); return 0
    return 2
