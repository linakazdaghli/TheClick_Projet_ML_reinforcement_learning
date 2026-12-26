"""Lance l'interface en local. A placer à côté de mountaincar_qlearning_v7.py."""
import ast, json, math, webbrowser
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

import joblib
import numpy as np
from numba import njit

ICI = Path(__file__).parent
source = (ICI / "mountaincar_qlearning_v7.py").read_text(encoding="utf-8")
lignes = source.splitlines()

# 1. Reconstruire la page, commentée dans l'export Colab
debut = next(i for i, l in enumerate(lignes) if l.startswith("# %%writefile interface.html")) + 1
page = []
for l in lignes[debut:]:
    if not l.startswith("#"):
        break
    page.append(l[2:])
PAGE = "\n".join(page).replace("python app.py", "python lancer.py").replace("localhost:8000", "localhost:8001")

# 2. Charger uniquement les fonctions et constantes utiles (sans relancer tout le notebook)
propre = "\n".join("" if l.startswith(("!", "%")) else l for l in lignes)
definitions = {}
for n in ast.parse(propre).body:
    if isinstance(n, ast.FunctionDef):
        definitions[n.name] = n
    elif isinstance(n, ast.Assign):
        for cible in n.targets:
            for m in ast.walk(cible):
                if isinstance(m, ast.Name) and (m.id.isupper() or m.id == "memoire"):
                    definitions.setdefault(m.id, n)
a_voir, vus = ["CONFIGS", "entrainer_table", "evaluer_table", "GRAINE_EVAL_TEST"], set()
while a_voir:
    nom = a_voir.pop()
    if nom in definitions and nom not in vus:
        vus.add(nom)
        a_voir += [m.id for m in ast.walk(definitions[nom]) if isinstance(m, ast.Name)]
noeuds = sorted({definitions[v] for v in vus}, key=lambda n: n.lineno)
code = {"np": np, "math": math, "njit": njit, "joblib": joblib}
exec(compile(ast.Module(body=noeuds, type_ignores=[]), "notebook", "exec"), code)


class Interface(BaseHTTPRequestHandler):
    def envoyer(self, type_, corps):
        self.send_response(200)
        self.send_header("Content-Type", type_)
        self.end_headers()
        self.wfile.write(corps)

    def do_GET(self):
        self.envoyer("text/html; charset=utf-8", PAGE.encode("utf-8"))

    def do_POST(self):
        d = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        reglage = list(code["CONFIGS"].values())[int(d["config"])]
        q, scores = code["entrainer_table"](*reglage, int(d["n"]), int(d["episodes"]), 0)
        r = {"q": q.ravel().tolist(),
             "courbe": scores.reshape(100, -1).mean(axis=1).tolist(),
             "score": float(code["evaluer_table"](q, code["GRAINE_EVAL_TEST"]))}
        self.envoyer("application/json", json.dumps(r).encode())


serveur = HTTPServer(("127.0.0.1", 8001), Interface)
print("Interface prête : http://localhost:8001  (Ctrl+C pour arrêter)")
webbrowser.open("http://localhost:8001")
serveur.serve_forever()
