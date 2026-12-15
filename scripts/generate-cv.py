#!/usr/bin/env python3
"""Genera cv.pdf desde cv.md con Chrome/Chromium, sin dependencias Python externas."""

from __future__ import annotations

import argparse
import html
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent.parent
CHROME_CANDIDATES = (
    "google-chrome",
    "google-chrome-stable",
    "chromium",
    "chromium-browser",
)

PRINT_CSS = """
@page { size: A4; margin: 9mm 11mm 9mm 11mm; }
* { box-sizing: border-box; }
body { font-family: Arial, Helvetica, sans-serif; font-size: 9pt; line-height: 1.22; color: #151515; margin: 0; }
h1 { font-size: 19pt; line-height: 1.1; text-align: center; margin: 0 0 5pt; }
h1 + p { text-align: center; font-size: 10.3pt; font-weight: bold; }
h1 ~ p:nth-of-type(2), h1 ~ p:nth-of-type(3) { text-align: center; }
h2 { font-size: 12.5pt; margin: 7pt 0 3pt; padding-bottom: 2pt; border-bottom: 1px solid #555; break-after: avoid-page; }
h2 + p { break-after: avoid-page; }
h3 { font-size: 10pt; line-height: 1.2; margin: 0 0 2pt; break-after: avoid-page; }
p { margin: 0 0 3.5pt; orphans: 2; widows: 2; break-inside: avoid-page; }
ul { margin: 1pt 0 4pt 15pt; padding: 0; }
li { margin: 0 0 2pt; padding-left: 1pt; break-inside: avoid-page; }
.entry { margin-top: 5.5pt; break-inside: avoid-page; }
hr { border: 0; margin: 2pt 0; }
a { color: #151515; text-decoration: none; overflow-wrap: anywhere; }
code { font-family: "Courier New", monospace; font-size: 8.8pt; }
"""


def inline_markdown(text: str) -> str:
    """Convierte el subconjunto de Markdown usado en cv.md y escapa el resto."""
    text = html.escape(text, quote=False)
    text = re.sub(
        r"\[([^\]]+)\]\((https?://[^)]+)\)",
        r'<a href="\2">\1</a>',
        text,
    )
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    return text


def markdown_to_html(markdown: str) -> str:
    """Genera una página de impresión agrupando cada puesto/proyecto en una unidad."""
    body: list[str] = []
    in_list = False
    in_entry = False

    for raw_line in markdown.splitlines():
        line = raw_line.strip()
        if not line:
            if in_list:
                body.append("</ul>")
                in_list = False
            continue

        if line.startswith("## ") or line == "---" or line.startswith("### "):
            if in_list:
                body.append("</ul>")
                in_list = False
            if in_entry:
                body.append("</section>")
                in_entry = False

        if line.startswith("### "):
            body.append(f'<section class="entry"><h3>{inline_markdown(line[4:])}</h3>')
            in_entry = True
        elif line.startswith("## "):
            body.append(f"<h2>{inline_markdown(line[3:])}</h2>")
        elif line.startswith("# "):
            body.append(f"<h1>{inline_markdown(line[2:])}</h1>")
        elif line == "---":
            body.append("<hr>")
        elif line.startswith("- "):
            if not in_list:
                body.append("<ul>")
                in_list = True
            body.append(f"<li>{inline_markdown(line[2:])}</li>")
        else:
            body.append(f"<p>{inline_markdown(line)}</p>")

    if in_list:
        body.append("</ul>")
    if in_entry:
        body.append("</section>")

    return (
        '<!doctype html><html lang="es"><head><meta charset="utf-8">'
        "<title>CV — Enaide Corrales Fernández</title>"
        f"<style>{PRINT_CSS}</style></head><body>"
        + "\n".join(body)
        + "</body></html>"
    )


def find_chrome(explicit_path: str | None) -> str:
    if explicit_path:
        path = shutil.which(explicit_path) or explicit_path
        if Path(path).is_file() and os.access(path, os.X_OK):
            return str(path)
        raise RuntimeError(f"No se puede ejecutar Chrome/Chromium: {explicit_path}")

    for candidate in CHROME_CANDIDATES:
        path = shutil.which(candidate)
        if path:
            return path
    raise RuntimeError(
        "No se encontró Chrome/Chromium. Instálalo o indica su ruta con --chrome."
    )


def pdf_summary(pdf_path: Path) -> str:
    pdfinfo = shutil.which("pdfinfo")
    if not pdfinfo:
        return f"{pdf_path.stat().st_size} bytes"
    result = subprocess.run(
        [pdfinfo, str(pdf_path)], capture_output=True, text=True, check=False
    )
    if result.returncode:
        return f"{pdf_path.stat().st_size} bytes"
    pages = re.search(r"^Pages:\s+(\d+)", result.stdout, re.MULTILINE)
    page_size = re.search(r"^Page size:\s+(.+)$", result.stdout, re.MULTILINE)
    details = [f"{pages.group(1)} páginas" if pages else "páginas no detectadas"]
    if page_size:
        details.append(page_size.group(1))
    details.append(f"{pdf_path.stat().st_size} bytes")
    return " · ".join(details)


def generate_pdf(source: Path, output: Path, chrome_path: str | None) -> None:
    if not source.is_file():
        raise RuntimeError(f"No existe el archivo fuente: {source}")
    output.parent.mkdir(parents=True, exist_ok=True)
    chrome = find_chrome(chrome_path)

    with tempfile.TemporaryDirectory(prefix="cv-pdf-") as temp_dir_name:
        temp_dir = Path(temp_dir_name)
        html_path = temp_dir / "cv.html"
        candidate_pdf = temp_dir / "cv.pdf"
        html_path.write_text(
            markdown_to_html(source.read_text(encoding="utf-8")), encoding="utf-8"
        )

        command = [
            chrome,
            "--headless",
            "--disable-gpu",
            "--no-sandbox",
            "--no-pdf-header-footer",
            f"--print-to-pdf={candidate_pdf}",
            html_path.as_uri(),
        ]
        result = subprocess.run(
            command, capture_output=True, text=True, timeout=90, check=False
        )
        if result.returncode:
            raise RuntimeError(
                f"Chrome terminó con código {result.returncode}:\n{result.stderr.strip()}"
            )
        if (
            not candidate_pdf.is_file()
            or candidate_pdf.stat().st_size < 1000
            or not candidate_pdf.read_bytes().startswith(b"%PDF-")
        ):
            raise RuntimeError("Chrome no produjo un PDF válido.")

        # Copia primero dentro del sistema de archivos de destino y sustituye de forma atómica.
        with tempfile.NamedTemporaryFile(
            dir=output.parent, prefix=f".{output.name}.", delete=False
        ) as staged:
            staged_path = Path(staged.name)
        try:
            shutil.copyfile(candidate_pdf, staged_path)
            os.replace(staged_path, output)
        finally:
            staged_path.unlink(missing_ok=True)

    print(f"PDF generado: {output}")
    print(pdf_summary(output))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=ROOT / "cv.md")
    parser.add_argument("--output", type=Path, default=ROOT / "cv.pdf")
    parser.add_argument("--chrome", help="Ruta opcional a Chrome/Chromium")
    args = parser.parse_args()
    try:
        generate_pdf(args.input.resolve(), args.output.resolve(), args.chrome)
    except (RuntimeError, OSError, subprocess.TimeoutExpired) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
