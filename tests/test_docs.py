#!/usr/bin/env python3
"""Docs repo checks: modules, links, tokens, branding assets, signing."""
import json, pathlib, subprocess, sys, unittest
ROOT = pathlib.Path(__file__).resolve().parent.parent
class DocsTest(unittest.TestCase):
    def run_tool(self, name):
        r = subprocess.run([sys.executable, str(ROOT/"tools"/name)], capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr); return r.stdout
    def test_modules(self): self.assertIn("modules OK", self.run_tool("check_modules.py"))
    def test_links(self): self.assertIn("links OK", self.run_tool("check_links.py"))
    def test_tokens_match_css(self):
        tokens = json.loads((ROOT/"branding/design-tokens.json").read_text(encoding="utf-8"))
        css = (ROOT/"branding/tokens.css").read_text(encoding="utf-8")
        for k, v in tokens["color"].items(): self.assertIn(f"--gv-{k}: {v};", css)
        self.assertEqual(tokens["color"]["primary"], "#8B5CF6")
    def test_branding_assets(self):
        for name in ("logo.webp", "app-icon.png", "gv-coin.webp"):
            p = ROOT/"branding/assets"/name
            self.assertTrue(p.exists() and p.stat().st_size > 1000, name)
    def test_no_private_keys(self):
        for p in ROOT.rglob("*"):
            if p.is_file() and p.suffix in (".md", ".json", ".css", ".html", ".py"):
                self.assertNotIn("PRIVATE KEY" + "-----", p.read_text(encoding="utf-8", errors="ignore"), str(p))
if __name__ == "__main__": unittest.main()
