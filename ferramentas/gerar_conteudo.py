"""Gera conteudo/jogo.json a partir de ferramentas/ato1.py … ato4.py e projeto_final.py.
Uso: python3 ferramentas/gerar_conteudo.py [--conferir | --rascunho]"""
import json, os, sys
from pathlib import Path
AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from conteudo import ATOS, MUNDOS
RAIZ = AQUI.parent
from palavras import PALAVRAS
SITE = json.loads((RAIZ / "conteudo" / "site.json").read_text(encoding="utf-8"))
rascunho = "--rascunho" in sys.argv

missoes = []
for n in (1, 2, 3, 4):
    if rascunho and not (AQUI / f"ato{n}.py").exists(): continue
    missoes += __import__(f"ato{n}").M
PROJETO = None if rascunho and not (AQUI / "projeto_final.py").exists() else __import__("projeto_final").PROJETO
ids = [m["id"] for m in missoes]
assert len(ids) == len(set(ids)), "ids repetidos"
mundos = []
for n, nome, tema in MUNDOS:
    ms = [m["id"] for m in missoes if m["mundo"] == n]
    assert len(ms) == 3 or rascunho, (n, ms)
    s = SITE["mundos"][n - 1]
    mundos.append({"numero": n, "nome": nome, "tema": tema, "ato": int(s["ato"]), "missao": s["missao"], "sabe": s["sabe"], "missoes": ms})
dados = {"versao": 1, "atos": ATOS, "mundos": mundos, "ordem": [x for mu in mundos for x in mu["missoes"]], "missoes": {m["id"]: m for m in missoes}}
if PROJETO: dados["projeto"] = PROJETO
# a tela em palavras: toda página tem a descrição de como ela chega
faltam, usadas = [], set()
def descrever(chave, peca):
    if not (isinstance(peca, dict) and peca.get("html")): return
    usadas.add(chave)
    if chave in PALAVRAS: peca["palavras"] = PALAVRAS[chave]
    if not peca.get("palavras"): faltam.append(chave)
for m in missoes:
    for i, ex in enumerate([*m["etapas"], m["transf"]], 1):
        descrever(f"{m['id']}.{i}", ex); [descrever(f"{m['id']}.{i}c", c) for c in ex.get("contexto") or []]
for i, d in enumerate((PROJETO or {}).get("decisoes", []), 1):
    descrever(f"projeto.{i}", d.get("lab")); [descrever(f"projeto.{i}c", c) for c in d.get("contexto") or []]
assert not faltam and set(PALAVRAS) <= usadas, ("páginas sem a tela em palavras", faltam, set(PALAVRAS) - usadas)
texto = json.dumps(dados, ensure_ascii=False, separators=(",", ":"))
arq = RAIZ / "conteudo" / "jogo.json"
if "--conferir" in sys.argv:
    if not arq.exists() or arq.read_text(encoding="utf-8") != texto: sys.exit("conteudo/jogo.json desatualizado: rode python3 ferramentas/gerar_conteudo.py")
    print(f"conteudo/jogo.json em dia: {len(mundos)} mundos, {len(missoes)} missões.")
else:
    arq.write_text(texto, encoding="utf-8")
    print(f"conteudo/jogo.json gerado: {len(mundos)} mundos, {len(missoes)} missões, {len(texto) // 1024} KB.")
