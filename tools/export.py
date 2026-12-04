"""Export one self-contained Overleaf project. Python 3 standard library."""
from pathlib import Path
import argparse, shutil, tempfile, zipfile

ROOT = Path(__file__).resolve().parents[1]
TYPES = ("Thesis", "Coursework", "Courseproject", "Lab", "Calculation", "Practice", "Research")
p = argparse.ArgumentParser()
p.add_argument("type", choices=TYPES)
p.add_argument("--out", type=Path, default=ROOT / "dist")
args = p.parse_args()
if not (ROOT / "core/gost-report.cls").is_file():
    p.error("Initialize dependency: git submodule update --init --recursive")
args.out.mkdir(parents=True, exist_ok=True)
target = args.out / (args.type.lower() + "-overleaf.zip")
with tempfile.TemporaryDirectory() as temp:
    d = Path(temp)
    for folder in ("profiles", "components", "config", "content", "figures"):
        if (ROOT / folder).exists():
            shutil.copytree(ROOT / folder, d / folder)
    (d / "core").mkdir()
    shutil.copy2(ROOT / "core/gost-report.cls", d / "core/gost-report.cls")
    shutil.copytree(ROOT / "core/styles", d / "core/styles")
    shutil.copy2(ROOT / "main.tex", d / "main.tex")
    shutil.copy2(ROOT / "omstu-report.cls", d / "omstu-report.cls")
    shutil.copy2(ROOT / ".latexmkrc", d / ".latexmkrc")
    (d / "config/document-type.tex").write_text("\\OmstuUseType{" + args.type + "}\n", encoding="utf-8")
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(d.rglob("*")):
            if f.is_file():
                z.write(f, f.relative_to(d))
print(target)
