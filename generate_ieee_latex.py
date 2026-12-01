from pathlib import Path
import re
import unicodedata

SOURCE = Path("AutoTrust_Research_Paper.md")
TARGET = Path("AutoTrust_IEEE_Overleaf.tex")


def repair_encoding(value: str) -> str:
    """Repair the UTF-8 text that was previously decoded as Windows-1252."""
    if any(token in value for token in ("â", "Ã", "Â")):
        try:
            value = value.encode("latin1").decode("utf-8")
        except UnicodeError:
            pass
    replacements = {
        "–": "--", "—": "---", "‑": "-", "−": "-", "≤": r"$\\leq$",
        "≥": r"$\\geq$", "²": r"$^2$", "³": r"$^3$", "’": "'",
        "‘": "'", "“": '"', "”": '"', "…": "...",
    }
    value = "".join(replacements.get(char, char) for char in value)
    return unicodedata.normalize("NFKD", value).encode("ascii", "ignore").decode("ascii")


def latex_text(value: str) -> str:
    value = repair_encoding(value.strip())
    # Preserve inline mathematics and code while escaping ordinary prose.
    tokens = []
    def save(match):
        tokens.append(match.group(1))
        return f"@@TOKEN{len(tokens)-1}@@"
    value = re.sub(r"\\\((.*?)\\\)", lambda m: save(re.match(r"(.*)", "$" + m.group(1) + "$")), value)
    value = re.sub(r"`([^`]+)`", lambda m: save(re.match(r"(.*)", r"\\texttt{" + m.group(1) + "}")), value)
    value = re.sub(r"\*\*(.+?)\*\*", r"\\textbf{\1}", value)
    value = re.sub(r"\*(.+?)\*", r"\\emph{\1}", value)
    value = value.replace("\\", "@@BS@@")
    for old, new in [("&", r"\\&"), ("%", r"\\%"), ("#", r"\\#"), ("_", r"\\_"), ("^", r"\\textasciicircum{}"), ("~", r"\\textasciitilde{}")] :
        value = value.replace(old, new)
    value = value.replace("@@BS@@", r"\\")
    def restore(match):
        return tokens[int(match.group(1))]
    return re.sub(r"@@TOKEN(\d+)@@", restore, value)


def flush_paragraph(buffer, out):
    if buffer:
        out.append(latex_text(" ".join(buffer)))
        out.append("")
        buffer.clear()


def clean_heading(value: str) -> str:
    """IEEEtran supplies section numbers, so remove Markdown's manual ones."""
    return re.sub(r"^\d+(?:\.\d+)?\.?\s+", "", value)


def main():
    raw = SOURCE.read_text(encoding="utf-8")
    raw = repair_encoding(raw)
    lines = raw.splitlines()
    out = [r"\documentclass[conference]{IEEEtran}", r"\usepackage[T1]{fontenc}",
           r"\usepackage[utf8]{inputenc}", r"\usepackage{graphicx}",
           r"\usepackage{amsmath}", r"\usepackage{url}", r"\usepackage{booktabs}",
           r"\begin{document}",
           r"\title{AutoTrust: An Interpretable Used-Car Valuation and Purchase-Decision Support Platform}",
           r"\author{\IEEEauthorblockN{Mr. Umesh Mahajan\IEEEauthorrefmark{1}, Prof. Shraddha Murude\IEEEauthorrefmark{2}}",
           r"\IEEEauthorblockA{Department of MCA\\Indira College of Engineering \& Management, Pune, India\\",
           r"\IEEEauthorrefmark{1}PRN: MC25OB1061 \quad \IEEEauthorrefmark{2}Project Guide}",
           r"\maketitle"]
    paragraph, in_abstract, in_keywords, in_refs, in_equation, in_code, in_table = [], False, False, False, False, False, False
    table_title = ""
    for line in lines:
        stripped = line.strip()
        if stripped == "---" or stripped.startswith("**RESEARCH ARTICLE**") or stripped.startswith("**Umesh Mahajan**") or stripped.startswith("*Department of MCA") or stripped.startswith("**PRN No."):
            continue
        if stripped.startswith("# "):
            continue
        if stripped.startswith("## Abstract"):
            flush_paragraph(paragraph, out); out.append(r"\begin{abstract}"); in_abstract = True; continue
        if stripped.startswith("**Keywords:**"):
            flush_paragraph(paragraph, out)
            if in_abstract: out.append(r"\end{abstract}"); in_abstract = False
            out.extend([r"\begin{IEEEkeywords}", latex_text(stripped.replace("**Keywords:**", "")), r"\end{IEEEkeywords}"])
            continue
        if stripped.startswith("## References"):
            flush_paragraph(paragraph, out); in_refs = True; out.append(r"\begin{thebibliography}{99}"); continue
        if stripped.startswith("## Appendix"):
            flush_paragraph(paragraph, out)
            if in_refs: out.append(r"\end{thebibliography}"); in_refs = False
            out.append(r"\appendices"); out.append(r"\section{" + latex_text(stripped[3:]) + "}"); continue
        if stripped.startswith("## "):
            flush_paragraph(paragraph, out); out.append(r"\section{" + latex_text(clean_heading(stripped[3:])) + "}"); continue
        if stripped.startswith("### "):
            flush_paragraph(paragraph, out); out.append(r"\subsection{" + latex_text(clean_heading(stripped[4:])) + "}"); continue
        if in_refs and re.match(r"^\[\d+\]", stripped):
            match = re.match(r"^\[(\d+)\]\s*(.*)", stripped)
            out.append(r"\bibitem{ref" + match.group(1) + "}" + latex_text(match.group(2)))
            continue
        if stripped == "```mermaid":
            flush_paragraph(paragraph, out); in_code = True; continue
        if stripped == "```" and in_code:
            in_code = False
            out.extend([r"\begin{figure}[!t]", r"\centering", r"\fbox{\parbox{0.92\columnwidth}{\centering Architecture/workflow diagram placeholder. Replace this box with your exported system diagram in Overleaf.}}", r"\caption{AutoTrust system architecture and workflow.}", r"\label{fig:architecture}", r"\end{figure}"])
            continue
        if in_code:
            continue
        if stripped == "$$":
            flush_paragraph(paragraph, out)
            out.append(r"\begin{equation}" if not in_equation else r"\end{equation}")
            in_equation = not in_equation
            continue
        if in_equation:
            out.append(repair_encoding(stripped)); continue
        if stripped.startswith("$$") and stripped.endswith("$$") and len(stripped) > 4:
            flush_paragraph(paragraph, out)
            out.extend([r"\begin{equation}", repair_encoding(stripped[2:-2]), r"\end{equation}"])
            continue
        if stripped.startswith("|") and stripped.endswith("|"):
            flush_paragraph(paragraph, out)
            if re.fullmatch(r"\|[\s|:-]+\|", stripped):
                continue
            cells = [latex_text(c.strip()) for c in stripped.strip("|").split("|")]
            if not in_table:
                in_table = True
                out.extend([r"\begin{table}[!t]", r"\caption{AutoTrust implementation summary}", r"\centering", r"\footnotesize", r"\begin{tabular}{p{0.25\columnwidth} p{0.68\columnwidth}}", r"\toprule"])
            out.append(" & ".join(cells[:2]) + r" \\")
            continue
        if in_table:
            out.extend([r"\bottomrule", r"\end{tabular}", r"\end{table}"])
            in_table = False
        if not stripped:
            flush_paragraph(paragraph, out)
        else:
            paragraph.append(stripped)
    flush_paragraph(paragraph, out)
    if in_table: out.extend([r"\bottomrule", r"\end{tabular}", r"\end{table}"])
    if in_refs: out.append(r"\end{thebibliography}")
    out.append(r"\end{document}")
    # The source strings are raw strings; normalize their doubled command
    # separators so the generated file contains standard LaTeX commands.
    rendered = "\n".join(out).replace("\\\\", "\\") + "\n"
    TARGET.write_text(rendered, encoding="utf-8")
    print(f"Wrote {TARGET} with {len(out)} LaTeX lines")


if __name__ == "__main__":
    main()
