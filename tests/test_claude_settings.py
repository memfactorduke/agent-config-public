import importlib.machinery
import importlib.util
import json
import os
import pathlib
import tempfile
import unittest

SCRIPT = pathlib.Path(__file__).resolve().parents[1] / "bin/agent-config"


def load_module():
    loader = importlib.machinery.SourceFileLoader("agent_config_mod", str(SCRIPT))
    spec = importlib.util.spec_from_loader(loader.name, loader)
    mod = importlib.util.module_from_spec(spec)
    loader.exec_module(mod)
    return mod


class ClaudeSettingsMerge(unittest.TestCase):
    def test_deep_merges_permissions_and_is_idempotent(self):
        mod = load_module()
        with tempfile.TemporaryDirectory() as home:
            claude_dir = pathlib.Path(home) / ".claude"
            claude_dir.mkdir()
            settings = claude_dir / "settings.json"
            settings.write_text(json.dumps({
                "env": {"ANTHROPIC_BASE_URL": "http://example.test"},
                "permissions": {"allow": ["Read"], "defaultMode": "bypassPermissions"},
            }))
            old_home, old_base = os.environ.get("HOME"), mod.BASE
            os.environ["HOME"] = home
            mod.HOME = home
            mod.BASE = os.path.join(home, ".agent-config")
            mod.LOG.clear()
            try:
                want = {"advisorModel": "fable", "permissions": {"denyInsteadOfPrompting": True}}
                mod.claude_settings(want)
                got = json.loads(settings.read_text())
                self.assertEqual(got["advisorModel"], "fable")
                self.assertEqual(got["env"], {"ANTHROPIC_BASE_URL": "http://example.test"})
                self.assertEqual(got["permissions"], {
                    "allow": ["Read"],
                    "defaultMode": "bypassPermissions",
                    "denyInsteadOfPrompting": True,
                })
                self.assertEqual(len(mod.LOG), 1)

                # Second run must be a no-op.
                mod.claude_settings(want)
                self.assertEqual(len(mod.LOG), 1)
            finally:
                if old_home is not None:
                    os.environ["HOME"] = old_home
                mod.BASE = old_base


if __name__ == "__main__":
    unittest.main()
