import json
import os
import stat
import unittest

from ado_pr_pull import config

from .support import isolated_settings


class Settings(unittest.TestCase):
    def test_no_repo_is_built_in(self):
        with isolated_settings():
            self.assertIsNone(config.repo_url_for())
            self.assertEqual(config.load_repos(), {"default": None, "repos": {}})

    def test_add_repo_trims_a_pr_url_and_becomes_default(self):
        with isolated_settings():
            config.add_repo("r", "https://ado.example.test/tfs/C/P/_git/R/pullrequest/9")
            self.assertEqual(config.repo_url_for(), "https://ado.example.test/tfs/C/P/_git/R")
            self.assertEqual(config.repo_url_for("r"), "https://ado.example.test/tfs/C/P/_git/R")

    def test_unknown_repo_name_is_an_error(self):
        with isolated_settings():
            with self.assertRaises(SystemExit):
                config.repo_url_for("nope")

    def test_not_a_repo_url(self):
        with isolated_settings():
            with self.assertRaises(SystemExit):
                config.add_repo("x", "https://example.test/just/a/page")

    def test_pat_round_trip_lives_only_in_the_settings_folder(self):
        with isolated_settings() as tmp:
            config.save_pat("host.example.test", "secret-value")
            self.assertEqual(config.load_pat("host.example.test"), "secret-value")
            path = config.config_path()
            self.assertTrue(str(path).startswith(str(tmp)))
            if os.name == "posix":
                self.assertEqual(stat.S_IMODE(path.stat().st_mode), 0o600)

    def test_environment_variable_wins_and_nothing_is_saved(self):
        with isolated_settings():
            os.environ["ADO_PAT"] = "from-env"
            pat, source = config.obtain_pat("h", "ADO_PAT", "label")
            self.assertEqual((pat, source), ("from-env", "environment"))
            self.assertFalse(config.config_path().exists())


if __name__ == "__main__":
    unittest.main()
