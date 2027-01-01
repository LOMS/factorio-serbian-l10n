"""Compiles the locale and copies it into the game. Replaced files are saved to backup/ first."""
import argparse
import sys
import time
import zipfile
from pathlib import Path

from compile import compile_zip
from common import GAME, ROOT


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--game", type=Path, default=GAME, help="Factorio folder")
    parser.add_argument("--dry-run", action="store_true", help="only show what would change")
    args = parser.parse_args()
    if not (args.game / "data" / "core").is_dir():
        sys.exit(f"Not a Factorio folder: {args.game}")

    backup = ROOT / "backup" / time.strftime("%Y%m%d-%H%M%S")
    changed = 0
    with zipfile.ZipFile(compile_zip()) as archive:
        for name in archive.namelist():
            target, data = args.game / name, archive.read(name)
            # skip modules that are not installed (e.g. no Space Age)
            if not (args.game / "data" / name.split("/")[1]).is_dir():
                continue
            old = target.read_bytes() if target.exists() else None
            if old == data:
                continue
            changed += 1
            print(("new      " if old is None else "changed  ") + name)
            if args.dry_run:
                continue
            if old is not None:
                (backup / name).parent.mkdir(parents=True, exist_ok=True)
                (backup / name).write_bytes(old)
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data)
    print(f"Files: {changed}" + (f", backup: {backup}" if backup.exists() else ""))


if __name__ == "__main__":
    try:
        main()
    except PermissionError as error:
        sys.exit(f"No write permission (run as administrator): {error.filename}")
