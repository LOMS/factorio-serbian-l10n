# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

Serbian localization for Factorio and Space Age: Cyrillic (`sr`), plus Latin (`sr-Latn`) generated from it. The readme is in Serbian (Cyrillic); code comments and console output are in English.

## Commands

Python 3 standard library only. There is no test suite or linter; `just check` is the verification step.

```shell
just check            # coverage per module, stale keys, mismatched tags
just missing          # same, plus every untranslated string with its English text
just build            # build/factorio-serbian-locale.zip
just dry-run          # what install would change in the game folder
just install          # build, then copy into the game
just translit in.cfg out.cfg
```

Without `just`, run the scripts directly: `python -B tools/check.py --missing`, `python -B tools/install.py --dry-run`, and so on.

`check`, `dry-run` and `install` need a Factorio installation. Set `FACTORIO_PATH` to override the default in `tools/common.py`; `install` also accepts `--game <folder>`.

`install` overwrites files inside the game folder, so run it only when asked. It saves replaced files to `backup/<timestamp>/`. After a later install, the newest backup holds our own earlier build, not the gameэs originals.

## Architecture

- `src/<module>/` is the only place to edit translations, and it is Cyrillic only. Each folder name matches a game module under `data/` (`base`, `core`, `space-age`, `quality`, `recycler`, `elevated-rails`), and `tools/common.py:modules()` discovers modules from these folders.
- `tools/build.py` writes each source file into the zip twice, at `data/<module>/locale/sr/` and `.../sr-Latn/`, with paths relative to the Factorio folder. The Latin copy goes through `tools/translit.py`. `core/info.json` defines the language (name and font list), and the build overrides `language-name` for the Latin variant.
- `tools/install.py` builds first, then copies only changed files, skipping modules the game does not have.
- `tools/check.py` compares `src/<module>/<module>.cfg` with the game's `en` file by `(section, key)`. The English files are not in this repository, so read them from the game folder or use `just missing`.

## Translating

- `core` (the interface) is only partly translated. The other modules are complete.
- Translations are based on the game's `en`, `ru` and existing `sr` locales.
- Keep placeholders and rich-text tags (`__1__`, `__CONTROL__...__`, `__ENTITY__name__`, `[item=x]`) as in the English string. `check` compares which tags appear, not how many times.
- Do not mix Latin look-alike letters into Cyrillic words (`a`, `e`, `o`, `j`). They look identical, and `check` does not catch them.
- Transliteration converts every Cyrillic letter and leaves all other characters untouched, so text that should stay Latin in both variants is written in Latin in the source.

## Build artifact

`build/factorio-serbian-locale.zip` is tracked in git even though `build/` is in `.gitignore`. `just build` and `just install` both rewrite it, so it shows as modified afterwards.
