import json
import importlib.util
import tempfile
import zipfile
import re
import struct
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins/orinasako"
URL = "https://mcp.orinasako.com/mcp"
def load(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))

class PackageTests(unittest.TestCase):
    def test_identity(self):
        manifest = load("plugins/orinasako/plugin.json")
        self.assertEqual(manifest["name"], "orinasako")
        self.assertRegex(manifest["version"], r"^\d+\.\d+\.\d+$")
        self.assertEqual(manifest["extensions"]["com.openai"]["interface"]["capabilities"], ["Read", "Write"])
        for path in ("platforms/claude-code/.claude-plugin/plugin.json", "platforms/gemini-cli/gemini-extension.json"):
            self.assertEqual(load(path)["version"], manifest["version"])
    def test_openai_listing(self):
        manifest = load("plugins/orinasako/plugin.json")
        self.assertEqual(manifest["license"], "Apache-2.0")
        self.assertEqual(manifest["author"]["name"], "Orinasako")
        extension = manifest["extensions"]["com.openai"]
        interface = extension["interface"]
        for key in ("websiteURL", "supportURL", "privacyPolicyURL", "termsOfServiceURL"):
            self.assertTrue(interface[key].startswith("https://orinasako.com/"))
        self.assertLessEqual(len(interface["shortDescription"]), 30)
        self.assertTrue(extension["publication"]["release_notes"])

    def test_oauth(self):
        servers = load("plugins/orinasako/mcp.json")["mcpServers"]
        self.assertEqual(set(servers), {"orinasako"})
        server = servers["orinasako"]
        self.assertEqual(server["url"], URL)
        self.assertEqual(server["type"], "streamable-http")
        auth = server["extensions"]["com.openai"]["auth"]
        self.assertEqual(auth["type"], "oauth")
        self.assertEqual(auth["client"], {"mode":"dcr"})
        self.assertEqual(auth["defaultScopes"], ["mcp:read", "mcp:write"])
        self.assertEqual(auth["resource"], URL)
    def test_public_write_scopes(self):
        gemini = load("platforms/gemini-cli/gemini-extension.json")["mcpServers"]["orinasako"]
        self.assertEqual(gemini["oauth"], {"enabled": True, "scopes": ["mcp:read", "mcp:write"]})
        self.assertIs(gemini["trust"], False)
        auth = load("plugins/orinasako/mcp.json")["mcpServers"]["orinasako"]["extensions"]["com.openai"]["auth"]
        for scopes in (auth["defaultScopes"], gemini["oauth"]["scopes"]):
            self.assertFalse(any(scope.startswith("mcp:admin:") for scope in scopes))
        skill = (PLUGIN / "skills/orinasako/SKILL.md").read_text(encoding="utf-8")
        self.assertIn("confirmation explicite", skill)
        self.assertIn("idempotence", skill)
        self.assertIn("nouveau consentement", skill)

    def test_logo(self):
        data = (PLUGIN / "assets/logo.png").read_bytes()
        self.assertEqual(data[:8], b"\x89PNG\r\n\x1a\n")
        self.assertEqual(struct.unpack(">II", data[16:24]), (256,256))
        self.assertIn("#172a44", (PLUGIN / "assets/logo.svg").read_text())
    def test_platform_urls(self):
        for path, container, field in [("platforms/claude-code/.mcp.json","mcpServers","url"),("platforms/gemini-cli/gemini-extension.json","mcpServers","httpUrl"),("platforms/vscode/mcp.json","servers","url"),("platforms/cursor/mcp.json","mcpServers","url")]:
            self.assertEqual(load(path)[container]["orinasako"][field], URL)
    def test_skill_sync(self):
        skill = (PLUGIN / "skills/orinasako/SKILL.md").read_bytes()
        self.assertTrue(skill.startswith(b"---"))
        for name in ("claude-code","gemini-cli"):
            self.assertEqual((ROOT / f"platforms/{name}/skills/orinasako/SKILL.md").read_bytes(), skill)
    def test_no_credentials_or_local_executor(self):
        for path in list(PLUGIN.rglob("*.json")) + list((ROOT / "platforms").rglob("*.json")):
            data = path.read_text(encoding="utf-8")
            self.assertNotRegex(data, r'"(?:clientSecret|apiKey|accessToken|refreshToken|command|requires_local_executor)"\s*:')
    def test_logo_manifest_refs(self):
        interface = load("plugins/orinasako/plugin.json")["extensions"]["com.openai"]["interface"]
        for key in ("logo", "composerIcon"):
            self.assertTrue((PLUGIN / interface[key]).is_file())

    def test_license_in_all_archives(self):
        spec = importlib.util.spec_from_file_location("orinasako_packaging", ROOT / "scripts/package.py")
        packaging = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(packaging)
        self.assertIn("Apache License", (ROOT / "LICENSE").read_text(encoding="utf-8"))
        self.assertIn("Copyright 2026 Orinasako", (ROOT / "NOTICE").read_text(encoding="utf-8"))
        with tempfile.TemporaryDirectory() as tmp:
            for source in (PLUGIN, ROOT / "platforms/claude-code", ROOT / "platforms/gemini-cli"):
                target = Path(tmp) / (source.name + ".zip")
                packaging.write_archive(source, target)
                with zipfile.ZipFile(target) as archive:
                    self.assertIsNone(archive.testzip())
                    for name in ("LICENSE", "NOTICE"):
                        self.assertEqual(archive.namelist().count(name), 1)
                        self.assertEqual(archive.read(name), (ROOT / name).read_bytes())

if __name__ == "__main__":
    unittest.main()
