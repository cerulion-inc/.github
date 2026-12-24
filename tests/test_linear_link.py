"""Run the actual inline Python against synthetic GitHub events."""
import json
import os
import subprocess
import sys
import tempfile
import unittest

STEP = subprocess.check_output([
    "ruby", "-ryaml", "-e",
    'print YAML.load_file(".github/workflows/linear-link.yml").dig("jobs", "check", "steps", 0, "run")',
], text=True)


class LinkCheck(unittest.TestCase):
    def check(self, expected, body=None, title="Update", labels=(), author="user", event="pull_request"):
        pr = dict(title=title, body=body, head={"ref": "dev/demo-2"}, user={"login": author},
                  labels=[{"name": name} for name in labels])
        with tempfile.NamedTemporaryFile(mode="w") as payload:
            json.dump({"pull_request": pr} if event == "pull_request" else {}, payload)
            payload.flush()
            result = subprocess.run(
                [sys.executable, "-c", STEP], text=True, capture_output=True,
                env=dict(os.environ, TEAM="DEMO", GITHUB_EVENT_NAME=event, GITHUB_EVENT_PATH=payload.name),
            )
        self.assertEqual(result.returncode, expected, (pr, result.stderr))
        if expected:
            self.assertIn("::error", result.stdout)
        self.assertNotIn("sensitive", result.stdout + result.stderr)

    def test_linear_words(self):
        words = ("close closes closed closing fix fixes fixed fixing resolve resolves resolved resolving "
                 "complete completes completed completing implement implements implemented implementing "
                 "ref refs references toward towards").split()
        for word in words + ["linear issue", "part of", "contributes to", "relates to", "related to"]:
            self.check(0, f"Summary\n- {word.upper()}\tdEmO-2.")

    def test_targets(self):
        self.check(0, title="Fixes DEMO-3")
        for text in [
            "**Refs** (DEMO-1)", "Refs: **DEMO-9**", "Refs `DEMO-2`",
            "Fixes <https://linear.app/example/issue/DEMO-3/title>",
            'Refs [details](<https://linear.app/example/issue/DEMO-1/path> "title")',
            r'Refs [a](OPS-1 "t \" x"), [b](DEMO-2)',
            "Refs OPS-4. Contributes to DEMO-1", "Refs OPS-1, OPS-2, and DEMO-3",
            "Fixes OPS-1 & DEMO-3", "Related to: OPS-1; DEMO-4", "Refs OPS-1 DEMO-2",
            "Fixes [one [nested] label](https://linear.app/example/issue/DEMO-2/v(2))",
            "~~~python\nignore()\n~~~\nRefs DEMO-2",
            "Fixes the issue tracked by DEMO-3",
            "Refs (**DEMO-2**)", "Refs (<https://linear.app/example/issue/DEMO-3>)",
            "```text\nA literal ``` delimiter\n```\nRefs DEMO-4",
        ]:
            self.check(0, text)

    def test_no_link(self):
        self.check(1, title="DEMO-2")
        for text in [
            None, "sensitive", "DEMO-1", "Skip DEMO-1", "Ignore DEMO-1", "Linear: DEMO-1",
            "prefixes DEMO-1", "Refs DEMO-NEW", "Refs DEMO-0", "Refs DEMO-1x", "Refs xDEMO-1",
            "Refs OPS-1/DEMO-3", "Refs https://linear.app/DEMO-1/issue/OPS-1/DEMO-2",
            "Refs [DEMO-1](https://linear.app/example/issue/OPS-1)",
            "Refs [other](OPS-1 (DEMO-1))", "Refs [DEMO-1](https://example.org/DEMO-1)",
            "<!-- Fixes DEMO-1 -->", "```\nRefs DEMO-2\n```",
            "~~~\nFixes DEMO-1\n~~~", "~~~~python\n~~~\nRefs DEMO-2\n~~~~",
            "  ~~~text\r\nFixes DEMO-1\r\n  ~~~\r\n",
            "Refs [DEMO-3][issue]\n\n[issue]: https://linear.app/example/issue/OTHER-2",
            "Refs [ticket][linear]\n\n[Linear]: https://linear.app/example/issue/DEMO-2",
            "Refs [ticket][x]\n\n[x]: https://example.org\n[x]: https://linear.app/example/issue/DEMO-2",
            "[Release notes](https://example.org/fixes) DEMO-2 is deferred.",
            "````text\n```\nRefs DEMO-4\n```\n````",
        ]:
            self.check(1, text)

    def test_exemptions(self):
        for login in ["user", "dependabot[bot]", "devin-ai-integration[bot]"]:
            self.check(1, labels=["ci,no-linear", "no-linear-test"], author=login)
            self.check(0, labels=["ci", "no-linear"], author=login)
        self.check(0, event="merge_group")


if __name__ == "__main__":
    unittest.main()
