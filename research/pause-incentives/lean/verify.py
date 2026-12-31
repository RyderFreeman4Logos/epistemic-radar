"""Rebuild both modules and check the dependencies of every public theorem."""
from pathlib import Path
import hashlib
import re
import shutil
import subprocess
import sys
import tempfile

root = Path(__file__).resolve().parent
source = root / "PauseIncentives.lean"
extension = root / "PoliticalSupport.lean"
explore = root / "Explore.lean"
audit = root / "Audit.lean"
version = (root / "lean-toolchain").read_text().strip().split(":v")[-1]
allowed = {"propext", "Classical.choice", "Quot.sound"}
full = "--fresh" in sys.argv[1:]


def run(args, cwd, *, verbose=True):
    print("$", *args, flush=True)
    p = subprocess.run(args, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    if verbose or p.returncode:
        print(p.stdout.rstrip(), flush=True)
    p.check_returncode()
    return p.stdout


def public_names(text):
    # The source declares top-level theorems in flat namespaces.
    namespace = ""
    for line in text.splitlines():
        if line.startswith("namespace "):
            namespace = line.split()[1]
        m = re.match(r"^(?:@\[simp\] )?theorem ([\w']+)", line)
        if m:
            yield namespace + "." + m.group(1)


def check(condition, msg):
    if not condition:
        raise SystemExit(msg)


def main():
    for file in (source, extension, explore, audit):
        print(file.name, "SHA-256", hashlib.sha256(file.read_bytes()).hexdigest())
    v = run(["lean", "--version"], root)
    check(f"version {version}," in v, "Use the Lean version in lean-toolchain.")
    text = source.read_text(encoding="utf8")
    combined = text + "\n" + extension.read_text(encoding="utf8")
    check(not re.search(r"\b(sorry|admit|axiom|native_decide|sorryAx|unsafe)\b", combined),
          "Unexpected proof escape, declaration, or marker. Inspect source.")
    names = list(public_names(combined))
    check(names and len(set(names)) == len(names), "Review public theorem names.")
    check(audit.read_text(encoding="utf8").splitlines()[2:] ==
          ["#print axioms " + name for name in names], "Audit list is out of date.")
    with tempfile.TemporaryDirectory(prefix="pause-check-") as td:
        work = Path(td)
        for item in [source, extension, explore, audit, root / "lean-toolchain", root / "lakefile.toml"]:
            shutil.copyfile(item, work / item.name)
        run(["lake", "build"], work)
        for file in (source, extension, explore):
            run(["lake", "env", "lean", "-DwarningAsError=true", file.name], work)
        run(["lake", "env", "leanchecker", "--verbose", "PauseIncentives", "PoliticalSupport"], work)
        if full:
            run(["lake", "env", "leanchecker", "--verbose", "--fresh", "PoliticalSupport"], work)
        output = run(["lake", "env", "lean", "-DwarningAsError=true", audit.name], work)
        matches = re.findall(r"'([^']+)' (?:does not depend on any axioms|depends on axioms:\s*\[([^\]]*)\])", output)
        check([m[0] for m in matches] == names, "Unexpected or incomplete axiom report.")
        for name, deps in matches:
            used = {x.strip() for x in deps.split(",") if x.strip()}
            check(used <= allowed, f"Unexpected dependencies for {name}: {used - allowed}")
        # A real negative control. Change the failure probability claimed in the
        # proved three-person counterexample while preserving its proof.
        target = "failureProbability exampleRule = 1/2"
        check(text.count(target) == 1, "Negative control needs review.")
        wrong = work / "WrongClaim.lean"
        wrong.write_text(text.replace(target, "failureProbability exampleRule = 1/3"), encoding="utf8")
        p = subprocess.run(["lake", "env", "lean", wrong.name], cwd=work,
                           text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        check(p.returncode != 0 and "error" in p.stdout and "failureProbability" in p.stdout,
              "Expected rejection of the altered 1/3 claim. Output: " + p.stdout[:1000])
        print("Negative control passed. Lean rejected 1/3 in place of 1/2.")
    print(f"PASS. Replayed both modules and audited {len(names)} public theorems.")


if __name__ == "__main__":
    main()
