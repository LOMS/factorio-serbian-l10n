set windows-shell := ["powershell.exe", "-NoLogo", "-NoProfile", "-Command"]

# list commands
default:
    @just --list

# collect strings from the game into src/translations/
extract:
    python -B tools/extract.py

# create build/factorio-serbian-locale.zip
compile:
    python -B tools/compile.py

# compile and copy into the game (originals go to backup/)
install *args:
    python -B tools/install.py {{args}}

# show what install would change
dry-run *args:
    python -B tools/install.py --dry-run {{args}}

# publish a GitHub release from the pushed master, tagged with the game version or --tag <tag>
release *args:
    python -B tools/release.py {{args}}

# translation coverage and broken tags
check:
    python -B tools/check.py

# same, plus the list of untranslated strings
missing:
    python -B tools/check.py --missing
