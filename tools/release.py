"""Starts the release workflow on GitHub, which builds the pushed master and publishes it.

python tools/release.py [--tag TAG]
"""
import argparse
import subprocess
import sys


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tag", help="release tag (default: game version, then -v2, -v3...)")
    args = parser.parse_args()
    command = ["gh", "workflow", "run", "release.yml", "--ref", "master"]
    if args.tag:
        command += ["-f", f"tag={args.tag}"]
    sys.exit(subprocess.run(command).returncode)


if __name__ == "__main__":
    main()
