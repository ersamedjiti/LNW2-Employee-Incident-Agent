"""Baut die HTML-Datei des Prototyps aus den Quelldateien.
Aufruf im Ordner src:  python3 build.py
Ergebnis: ../incident-tool.html (eine Datei, ohne Server lauffähig)."""
import pathlib
here = pathlib.Path(__file__).parent
rd = lambda n: (here / n).read_text(encoding="utf-8")
wrap = lambda body: '<!doctype html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head><body>\n' + body + '</body></html>\n'

# Incident-Tool
js = "\n".join(rd(f) for f in ["data.js", "kb.js", "logic.js", "app.js"])
(here.parent / "incident-tool.html").write_text(wrap(rd("shell.html") + "<script>\n" + js + "</script>\n"), encoding="utf-8")

print("incident-tool.html gebaut")
