"""Build the whole site: python build.py   (the result goes in docs/)"""
import base64, re, shutil, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

here = Path(__file__).resolve().parent
site = here / "docs"

def run(*args):
    subprocess.run([sys.executable, "-m", *map(str, args)], check=True, cwd=here)

subprocess.run([sys.executable, "-c", "from jupyter_book.cli.main import main; main()",
                "build", ".", "-W"], check=True, cwd=here)
shutil.copytree(here / "_build/html", site, dirs_exist_ok=True)

def embed(match):
    """Put the picture inside the page, so that each deck is a single file."""
    data = base64.b64encode((here / "figures" / match[1]).read_bytes()).decode()
    return f'src="data:image/png;base64,{data}"'

def deck(nb):
    run("nbconvert", "--to", "slides", nb, "--template", "template", "--log-level=ERROR",
        f"--TemplateExporter.extra_template_basedirs={here / 'slides'}",
        "--TagRemovePreprocessor.enabled=True", "--TagRemovePreprocessor.remove_input_tags=remove-input",
        "--output-dir", site / "slides")
    page = site / "slides" / f"{nb.stem}.slides.html"
    html = re.sub(r'src="\.\./figures/([^"]+)"', embed, page.read_text(encoding="utf-8"))
    (site / "slides" / f"{nb.stem}.html").write_text(html, encoding="utf-8")
    page.unlink()

with ThreadPoolExecutor(4) as pool:
    list(pool.map(deck, sorted((here / "slides").glob("*.ipynb"))))
(site / ".nojekyll").touch()
print("Done. Open", site / "index.html")
