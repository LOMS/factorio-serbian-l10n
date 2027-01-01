# Српска локализација за Factorio

Ћирилица (`sr`) и латиница (`sr-Latn`, прави се аутоматски) за Factorio и Space Age. Основни рад урађен је уз помоћ ВИ, на основу `en`, `ru` и постојеће `sr` локализације из игре.

Преведени су `base`, `space-age`, `quality`, `recycler`, `elevated-rails`; `core` (интерфејс) само делимично.

## Како инсталирати

1. Преузети [factorio-serbian-locale.zip](https://github.com/LOMS/factorio-serbian-l10n/releases/latest/download/factorio-serbian-locale.zip).
2. Затворити игру и отворити њен фолдер (Steam: десни клик на Factorio → Manage → Browse local files).
3. Распаковати архиву у тај фолдер и дозволити замену фајлова. Windows: Extract All, па изабрати баш фолдер игре.
4. У игри, Settings → Interface, изабрати **Српски** или **Srpski (latinica)**.

На macOS фолдер игре је `factorio.app/Contents`: `ditto -x -k factorio-serbian-locale.zip путања/до/factorio.app/Contents`.

После ажурирања игре по потреби поновити инсталацију.

## Дорада локализације

Овај део је за оне који желе да исправљају или допуњују превод. За играње није потребан.

Преводи су у `src/translations/*.po`. Мењати само `msgstr`, и то **латиницом**: ћирилица се прави аутоматски. Речи које треба да остану латиницом уписују се у `src/keep-latin.txt`.

Потребни су Python 3 и инсталирана игра (путања: променљива `FACTORIO_PATH` или `tools/common.py`).

```shell
just extract   # преузме нове и измењене редове из игре
just check     # покривеност и покварене ознаке
just missing   # плус списак непреведених редова
just dry-run   # шта би install променио
just install   # билд + копирање у игру (оригинали иду у backup/)
just compile   # само архива: build/factorio-serbian-locale.zip
```

Без [just](https://github.com/casey/just) исто раде скрипте из `tools/`.

## Издање

Издање на GitHub-у (са `factorio-serbian-locale.zip`) прави GitHub Actions од онога што је послато на `master`. Потребан је [GitHub CLI](https://cli.github.com), пријављен преко `gh auth login`.

1. После ажурирања игре: `just extract`, па превести нове и измењене редове.
2. `just check`.
3. Комитовати и послати измене: `git push`.
4. Покренути издање:

```shell
just release                # ознака је верзија игре
just release --tag ознака   # задата ознака
```

5. Сачекати крај: `gh run watch` или картица Actions на GitHub-у.

Без `--tag` ознака је верзија игре из `src/game-version` (њу уписује `just extract`), на пример `2.1.28`, а ако већ постоји, `2.1.28-v2`, `-v3` итд. Задата ознака која већ постоји прекида издање.

Исто се може покренути и без рачунара са алатима: картица Actions → release → Run workflow.

Последње издање: https://github.com/LOMS/factorio-serbian-l10n/releases/latest/download/factorio-serbian-locale.zip
