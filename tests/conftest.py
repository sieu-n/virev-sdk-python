import subprocess

import generate

# Each test run writes src/virev/_generated.py from openapi.json before a test imports virev.
generate.main(["--from-snapshot"])
# Virev's main repo ignores the invented answers too, and the public repo holds them.
if generate.SHARED.is_dir():
    subprocess.run(["node", str(generate.SHARED / "invented-answers.mjs")], check=True)
