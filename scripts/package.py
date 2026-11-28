from pathlib import Path
import json
import zipfile

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins" / "orinasako"

def main():
    version = json.loads((PLUGIN / "plugin.json").read_text(encoding="utf-8"))["version"]
    dist = ROOT / "dist"
    dist.mkdir(exist_ok=True)
    for source, name in [(PLUGIN, "openai"), (ROOT / "platforms/claude-code", "claude-code"), (ROOT / "platforms/gemini-cli", "gemini-cli")]:
        target = dist / f"orinasako-{name}-{version}.zip"
        with zipfile.ZipFile(target, "w", compression=zipfile.ZIP_DEFLATED) as archive:
            for file in sorted(source.rglob("*")):
                if file.is_file():
                    assert not file.is_symlink()
                    entry = zipfile.ZipInfo(file.relative_to(source).as_posix(), (2020, 1, 1, 0, 0, 0))
                    entry.compress_type = zipfile.ZIP_DEFLATED
                    archive.writestr(entry, file.read_bytes())
        print(target)

if __name__ == "__main__":
    main()
