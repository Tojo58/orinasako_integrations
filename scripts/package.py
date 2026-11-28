from pathlib import Path
import json
import zipfile

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins" / "orinasako"
LEGAL_FILES = ("LICENSE", "NOTICE")

def write_archive(source, target):
    with zipfile.ZipFile(target, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        files = {file.relative_to(source).as_posix(): file
                 for file in source.rglob("*") if file.is_file()}
        for name in LEGAL_FILES:
            if name in files:
                raise ValueError(f"Duplicate legal file: {name}")
            files[name] = ROOT / name
        for name, file in sorted(files.items()):
            if file.is_symlink():
                raise ValueError(f"Symlink not allowed: {file}")
            entry = zipfile.ZipInfo(name, (2020, 1, 1, 0, 0, 0))
            entry.compress_type = zipfile.ZIP_DEFLATED
            archive.writestr(entry, file.read_bytes())

def main():
    version = json.loads((PLUGIN / "plugin.json").read_text(encoding="utf-8"))["version"]
    dist = ROOT / "dist"
    dist.mkdir(exist_ok=True)
    for source, name in [(PLUGIN, "openai"), (ROOT / "platforms/claude-code", "claude-code"), (ROOT / "platforms/gemini-cli", "gemini-cli")]:
        target = dist / f"orinasako-{name}-{version}.zip"
        write_archive(source, target)
        print(target)

if __name__ == "__main__":
    main()
