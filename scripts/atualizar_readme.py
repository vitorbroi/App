#!/usr/bin/env python3
"""Monta a tabela de downloads do README a partir de fontes/*.zip e apk/*.apk."""
import os, re, sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INI, FIM = "<!-- APKS:INICIO -->", "<!-- APKS:FIM -->"


def chave(v):
    return tuple(int(x) if x.isdigit() else 0 for x in re.split(r"[.]", v))


def versoes(pasta, padrao):
    d = os.path.join(RAIZ, pasta)
    r = {}
    if os.path.isdir(d):
        for f in os.listdir(d):
            m = re.fullmatch(padrao, f)
            if m:
                r[m.group(1)] = f
    return r


def tamanho(caminho):
    mb = os.path.getsize(caminho) / 1048576
    return f"{mb:.1f} MB"


def main():
    zips = versoes("fontes", r"OndaLauncher-(.+)-fonte\.zip")
    apks = versoes("apk", r"OndaLauncher-(.+)\.apk")
    todas = sorted(set(zips) | set(apks), key=chave, reverse=True)
    linhas = []
    com_apk = [v for v in todas if v in apks]
    if com_apk:
        v = com_apk[0]
        linhas.append(f"### [📲 Baixar o APK mais recente: versão {v}](apk/{apks[v]}?raw=true)\n")
        linhas.append("Toque no link, baixe e abra o arquivo para instalar. O Android vai pedir para permitir instalar de fontes desconhecidas.\n")
    else:
        linhas.append("Ainda não há APK publicado.\n")
    linhas.append("| Versão | APK (toque para baixar) | Tamanho | Código-fonte |")
    linhas.append("|:--|:--|:--|:--|")
    for v in todas:
        a = f"[📲 OndaLauncher-{v}.apk](apk/{apks[v]}?raw=true)" if v in apks else "—"
        t = tamanho(os.path.join(RAIZ, "apk", apks[v])) if v in apks else "—"
        z = f"[zip](fontes/{zips[v]})" if v in zips else "—"
        linhas.append(f"| **{v}** | {a} | {t} | {z} |")
    bloco = INI + "\n" + "\n".join(linhas) + "\n" + FIM

    caminho = os.path.join(RAIZ, "README.md")
    s = open(caminho, encoding="utf-8").read()
    if INI not in s or FIM not in s:
        sys.exit("README sem os marcadores de downloads")
    novo = re.sub(re.escape(INI) + ".*?" + re.escape(FIM), lambda _: bloco, s, flags=re.S)
    if novo != s:
        open(caminho, "w", encoding="utf-8").write(novo)
        print("README atualizado")
    else:
        print("README já estava atualizado")


main()
