import re
from pathlib import Path


def separar_prosa_sintaxe(texto: str, linguagem: str) -> tuple[int, int]:
    """Separa caracteres de prosa visível ao jogador dos caracteres de sintaxe/controle."""
    linhas_prosa = []

    for linha in texto.splitlines():
        l = linha.strip()
        if not l or l.startswith("//"):
            continue

        if linguagem == "moira":
            if l.startswith(
                (
                    "@",
                    "if ",
                    "elif ",
                    "else:",
                    "endif;",
                    "while ",
                    "endwhile;",
                    "for ",
                    "endfor;",
                    "break;",
                )
            ):
                continue
            if l.startswith(
                (
                    "title:",
                    "subtitle:",
                    "favicon:",
                    "author:",
                    "description:",
                    "language:",
                    "version:",
                )
            ):
                continue
            # Preserva texto visível de links (=>, =v, < >) e rótulos de inputs (__$var)
            l = re.sub(
                r"``\s*(?:=>|=v)\s*([^|(]+?)(?:\s*\([^)]*\))?(?:\s*\|[^`]*)?\s*``",
                r"\1",
                l,
            )
            l = re.sub(r"``\s*<\s*([^(]+?)\s*\([^)]*\)\s*>\s*``", r"\1", l)
            l = re.sub(r"``\s*__\$\w+(?:\[\d+\])?\(([^)]+)\)\{[^}]*\}\s*``", r"\1", l)
            # Remove demais comandos e marcações Markdown
            l = re.sub(r"``.*?``(\{[^}]*\})?", "", l)
            l = re.sub(r"#\w+#|:[a-z_]+:|^#+\s*|^>\s*|^-\s*|\*\*|\*", "", l)
            linhas_prosa.append(l.strip())

        elif linguagem == "twine":
            if l.startswith(("::", "{", "}", '"', "<img", "<span")):
                continue
            # Preserva texto visível de macros <<link>> / <<linkreplace>> e [[links]]
            l = re.sub(r'<<link(?:replace)?\s+"([^"]+)"[^>]*>>', r"\1", l)
            l = re.sub(r"\[\[([^\]-]+)->[^\]]+\]\]", r"\1", l)
            l = re.sub(r"<<.*?>>", "", l)
            l = re.sub(r"^!\s*|^>\s*|^\*\s*|\*\*|//", "", l)
            linhas_prosa.append(l.strip())

        elif linguagem == "ink":
            if l.startswith(("VAR ", "LIST ", "->", "===", "=", "~", "#", "{", "}")):
                continue
            # Preserva texto visível das escolhas * [Texto] e + [Texto]
            l = re.sub(r"^[*\-+]\s*\[([^\]]+)\]", r"\1", l)
            l = re.sub(r"->\s*\w+|\{[^}]*\}|^-\s*", "", l)
            linhas_prosa.append(l.strip())

    prosa = " ".join(p for p in linhas_prosa if p)
    total_sem_quebras = len(texto.replace("\n", ""))
    chars_prosa = len(prosa)
    chars_sintaxe = max(total_sem_quebras - chars_prosa, 0)
    return chars_prosa, chars_sintaxe


def analisar_arquivo(caminho: str, linguagem: str) -> dict:
    conteudo = Path(caminho).read_text(encoding="utf-8").replace("\r\n", "\n").strip()
    linhas = conteudo.splitlines()
    prosa, sintaxe = separar_prosa_sintaxe(conteudo, linguagem)
    pct_prosa = round(prosa / (prosa + sintaxe) * 100)

    return {
        "chars_com_espacos": len(conteudo),
        "chars_sem_espacos": len("".join(conteudo.split())),
        "linhas_totais": len(linhas),
        "linhas_uteis": len([l for l in linhas if l.strip()]),
        "pct_prosa": pct_prosa,
        "pct_sintaxe": 100 - pct_prosa,
    }


if __name__ == "__main__":
    arquivos = [
        ("Moira", "moira", "o legado da nevoa.mra"),
        ("Twine (SugarCube 2)", "twine", "o legado da nevoa.twee"),
        ("Ink (Inkle)", "ink", "o legado da nevoa.ink"),
    ]

    resultados = {nome: analisar_arquivo(arq, lang) for nome, lang, arq in arquivos}
    base = resultados["Moira"]

    print(
        f"{'Ferramenta':<22} | {'Chars (c/ esp.)':<18} | {'Chars (s/ esp.)':<15} | {'Linhas':<15} | {'Prosa / Sintaxe'}"
    )
    print("-" * 92)
    for nome, m in resultados.items():
        diff_c = (
            (m["chars_com_espacos"] - base["chars_com_espacos"])
            / base["chars_com_espacos"]
            * 100
        )
        diff_l = (
            (m["linhas_totais"] - base["linhas_totais"]) / base["linhas_totais"] * 100
        )
        print(
            f"{nome:<22} | {m['chars_com_espacos']} ({diff_c:+.1f}%)".ljust(18)
            + " | "
            f"{m['chars_sem_espacos']:<15} | "
            f"{m['linhas_totais']} ({diff_l:+.1f}%)".ljust(15)
            + " | "
            f"{m['pct_prosa']}% / {m['pct_sintaxe']}%"
        )
