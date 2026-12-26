"""Run deterministic checks in separate Python processes with assertions on."""
import argparse
import os
from pathlib import Path
import subprocess
import sys
from difflib import unified_diff

HERE = Path(__file__).resolve().parent

GROUPS = {
    "core": [
        "supplied/check_hand.py",
        "independent/verify_ico_two_faces.py",
        "supplied/check_icosa_net.py",
        "independent/verify_ico_diamond.py",
    ],
    "lattice": [
        "independent/verify_ico_shells.py",
        "independent/verify_ico_period5.py",
        "supplied/check_ico_branches.py",
    ],
    "jumps": [
        "supplied/check_left.py",
        "supplied/check_mix.py",
        "supplied/check_prune.py",
        "supplied/check_corner.py",
        "supplied/check_first.py",
        "supplied/check_support.py",
        "supplied/check_germ.py",
        "supplied/check_right.py",
    ],
}


def check_group(group, compare):
    results = []
    env = os.environ.copy()
    env.pop("PYTHONOPTIMIZE", None)
    for name in GROUPS[group]:
        path = HERE / name
        title = f"== {name} ==\n"
        print(title, end="", flush=True)
        completed = subprocess.run(
            [sys.executable, "-B", "-X", "utf8", path.name],
            cwd=path.parent, env=env, stdout=subprocess.PIPE,
            encoding="utf-8", check=False,
        )
        print(completed.stdout, end="", flush=True)
        if completed.returncode:
            raise SystemExit(f"{name} failed (exit {completed.returncode})")
        results.append(title + completed.stdout)
    if compare:
        expected = (HERE / "reference" / (group + ".txt")).read_text(encoding="utf-8")
        actual = "".join(results)
        if expected != actual:
            print("".join(unified_diff(expected.splitlines(True), actual.splitlines(True),
                                       fromfile="reference", tofile="actual")))
            raise SystemExit(f"{group} passed, but output differed from the reference")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("group", nargs="?", choices=["all", *GROUPS], default="all")
    parser.add_argument("--compare", action="store_true", help="Also compare stdout with saved logs")
    args = parser.parse_args()
    selected = list(GROUPS) if args.group == "all" else [args.group]
    for group in selected:
        check_group(group, args.compare)
    count = sum(len(GROUPS[group]) for group in selected)
    print(f"Passed {count} checks.")


if __name__ == "__main__":
    main()
