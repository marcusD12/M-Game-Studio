"""Install M-Game Studio skills from a verified local release. Python 3.9+."""
import argparse
import hashlib
import json
import re
import shutil
from pathlib import Path
from zipfile import ZipFile, BadZipFile

ROOT = Path(__file__).resolve().parent


def verify(root=ROOT):
    version = json.loads((root / "plugin.json").read_text(encoding="utf8"))["version"]
    if not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", version):
        raise ValueError("Invalid version")
    archive = root / "versions" / (version + ".zip")
    sums = (root / "SHA256SUMS").read_text().splitlines()
    digest = hashlib.sha256(archive.read_bytes()).hexdigest()
    if digest + "  versions/" + archive.name not in sums:
        raise ValueError("Checksum mismatch. Get a fresh checkout.")
    with ZipFile(archive) as z:
        names = [i.filename for i in z.infolist() if not i.is_dir()]
        expected = {"plugin.json", ".codex-plugin/plugin.json"}
        expected.update(p.relative_to(root).as_posix() for p in (root / "skills").rglob("*") if p.is_file())
        if set(names) != expected or len(names) != len(expected):
            raise ValueError("Release and source file lists differ")
        for name in names:
            if z.read(name) != (root / name).read_bytes():
                raise ValueError("Source differs from release in " + name)
    return archive


def install(target, dry=False):
    archive = verify()
    target = target.resolve(strict=True)
    dest = target / ".agents" / "skills"
    if dest.is_symlink() or dest.parent.is_symlink():
        raise ValueError("Refusing a linked installation directory")
    dest.resolve().relative_to(target)
    with ZipFile(archive) as z:
        files = [n for n in z.namelist() if n.startswith("skills/") and not n.endswith("/")]
        skills = sorted({n.split("/")[1] for n in files})
        if not skills or any("skills/" + s + "/SKILL.md" not in files for s in skills):
            raise ValueError("Incomplete package")
        for s in skills:
            if (dest / s).exists() or (dest / s).is_symlink():
                raise FileExistsError("Skill already exists at " + str(dest / s))
        print("Verified", archive.name, "-", len(skills), "skills for", dest)
        if dry:
            return
        dest.mkdir(parents=True, exist_ok=True)
        created = []
        try:
            for s in skills:
                (dest / s).mkdir()
                created.append(dest / s)
            for name in files:
                out = dest.joinpath(*name.split("/")[1:])
                out.parent.mkdir(parents=True, exist_ok=True)
                with out.open("xb") as f:
                    f.write(z.read(name))
        except BaseException:
            for folder in created:
                shutil.rmtree(folder)
            raise
    print("Installed. Reopen your project in Codex.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path, help="Existing project directory")
    parser.add_argument("--dry-run", action="store_true", help="Verify and check for collisions only")
    args = parser.parse_args()
    try:
        install(args.project, args.dry_run)
    except (OSError, ValueError, BadZipFile, KeyError) as error:
        parser.error(str(error))
