# Assemble index.html : src/template.html + le dossier produit src/spec.md.
import pathlib
root = pathlib.Path(__file__).resolve().parent.parent
tpl = (root / "src" / "template.html").read_text(encoding="utf-8")
spec = (root / "src" / "spec.md").read_text(encoding="utf-8")
assert "/*SPEC*/" in tpl
(root / "index.html").write_text(tpl.replace("/*SPEC*/", spec), encoding="utf-8")
print("index.html construit")
