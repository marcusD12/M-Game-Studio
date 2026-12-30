"""Run from the repository root. Pass --catalog to refresh the index."""
import hashlib
import re
import sys
import tempfile
from pathlib import Path
from zipfile import ZipFile
from install import install, verify

rows = []
for p in sorted(Path("skills").glob("*/SKILL.md")):
    meta = p.read_text(encoding="utf8").split("---", 2)[1]
    name = p.parent.name
    assert "name: " + name in meta
    desc = re.search(r"^description: (.+)$", meta, re.M)[1].strip('"').replace("|", "&#124;")
    rows.append(f"| [{name}](../{p.as_posix()}) | {desc} |")

index = f"""# Explore {len(rows)} skills

Press **Ctrl+F** or **Cmd+F** to search by task, engine or skill name. Try *lighting*, *network* or *camera*. Select a name to read its instructions.

[Install](installation.md) · [Examples](../README.md#example-prompts) · [Project home](../README.md)

| Skill | When to use it |
| --- | --- |
""" + "\n".join(rows) + "\n"
catalog = Path("docs/catalog.md")
if sys.argv[1:] == ["--catalog"]:
    catalog.write_text(index, encoding="utf8")
assert index == catalog.read_text(encoding="utf8"), "Run python check.py --catalog"
assert rows
archives = set()
for line in Path("SHA256SUMS").read_text().splitlines():
    digest, filename = line.split()
    assert filename not in archives
    archives.add(filename)
    assert hashlib.sha256(Path(filename).read_bytes()).hexdigest() == digest, filename
    with ZipFile(filename) as z:
        assert z.testzip() is None, filename
assert archives == {p.as_posix() for p in Path("versions").glob("*.zip")}
with tempfile.TemporaryDirectory() as tmp:
    project = Path(tmp)
    install(project, dry=True)
    assert not list(project.iterdir())
    install(project)
    for p in Path("skills").rglob("*"):
        if p.is_file():
            assert p.read_bytes() == (project / ".agents" / p).read_bytes()
    marker = next(project.glob(".agents/skills/*/SKILL.md"))
    marker.write_bytes(b"local edit")
    try:
        install(project)
    except FileExistsError:
        pass
    else:
        raise AssertionError("Expected collision")
    assert marker.read_bytes() == b"local edit"
    (project / "plugin.json").write_bytes(Path("plugin.json").read_bytes())
    (project / "SHA256SUMS").write_bytes(Path("SHA256SUMS").read_bytes())
    (project / "versions").mkdir()
    (project / "versions" / verify().name).write_bytes(b"damaged")
    try:
        verify(project)
    except ValueError as exc:
        assert "Checksum mismatch" in str(exc)
    else:
        raise AssertionError("Accepted damaged archive")
print(len(rows), "skills and", len(archives), "archives passed")
