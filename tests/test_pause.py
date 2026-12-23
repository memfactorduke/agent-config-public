import importlib.machinery
import importlib.util
import os
import pathlib
import subprocess
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]


def load(name, path):
    loader = importlib.machinery.SourceFileLoader(name, str(path))
    spec = importlib.util.spec_from_loader(loader.name, loader)
    mod = importlib.util.module_from_spec(spec)
    loader.exec_module(mod)
    return mod


class Pause(unittest.TestCase):
    def setUp(self):
        self.mod = load("agent_config_pause", ROOT / "bin/agent-config")
        self.tmp = tempfile.TemporaryDirectory()
        self.home = self.tmp.name
        self.mod.HOME = self.home
        self.mod.BASE = os.path.join(self.home, ".agent-config")
        self.mod.LOG.clear()
        src = pathlib.Path(self.home, "src")
        for n in ("keepme", "dropme"):
            (src / n).mkdir(parents=True)
            (src / n / "SKILL.md").write_text(f"---\nname: {n}\n---\n")
        self.man = {
            "machines": {},
            "skill_sources": [{"name": "local", "dir": "src", "_base": self.home,
                               "skills": {"keepme": "all", "dropme": "all"}}],
            "skill_dirs": [os.path.join(self.home, "skills")],
        }

    def tearDown(self):
        self.tmp.cleanup()

    def installed(self):
        return sorted(p.name for p in pathlib.Path(self.home, "skills").iterdir())

    def test_pause_removes_with_backup_and_unpause_restores(self):
        state = {"skills": []}
        self.mod.skills(self.man, "studio", state, cleanup=False)
        self.assertEqual(self.installed(), ["dropme", "keepme"])

        self.man["pause"] = {"keep_skills": ["keepme"]}
        self.mod.skills(self.man, "studio", state, cleanup=False)
        self.assertEqual(self.installed(), ["keepme"])
        backups = list(pathlib.Path(self.mod.BASE, "backups").rglob("dropme/SKILL.md"))
        self.assertEqual(len(backups), 1)

        del self.man["pause"]
        self.mod.skills(self.man, "studio", state, cleanup=False)
        self.assertEqual(self.installed(), ["dropme", "keepme"])

    def test_paused_plugin_is_uninstalled_not_installed(self):
        calls = []

        def fake_run(cmd, cwd=None, check=True):
            calls.append(cmd)
            out = "pstack@cursor-plugins\n" if cmd[:3] == ["claude", "plugin", "list"] else ""
            return subprocess.CompletedProcess(cmd, 0, out, "")

        self.mod.run = fake_run
        self.mod.have = lambda tool: tool == "claude"
        man = {"machines": {}, "remove_plugins": [], "pause": {"plugins": ["pstack@cursor-plugins"]},
               "plugins": [{"id": "pstack@cursor-plugins", "tools": ["claude"], "machines": "all"}]}
        self.mod.plugins(man, "studio")
        self.assertIn(["claude", "plugin", "uninstall", "pstack@cursor-plugins"], calls)
        self.assertFalse([c for c in calls if c[:3] == ["claude", "plugin", "install"]])

    def test_public_manifest_drops_pause(self):
        pub = load("publish_public_pause", ROOT / "bin/publish-public")
        man = {"skill_sources": [], "pause": {"keep_skills": ["hillclimb"]}}
        self.assertNotIn("pause", pub.public_manifest(man))


if __name__ == "__main__":
    unittest.main()
