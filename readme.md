# Српска локализација за Factorio

Ћирилица (`sr`) и латиница (`sr-Latn`, прави се аутоматски) за Factorio и Space Age. Основни рад урађен је уз помоћ ВИ, на основу `en`, `ru` и постојеће `sr` локализације из игре.

Преведени су `base`, `space-age`, `quality`, `recycler`, `elevated-rails`; `core` (интерфејс) само делимично.

## Употреба

Потребан је Python 3. Путања до игре: променљива `FACTORIO_PATH` или `tools/common.py`.

```shell
just build     # build/factorio-serbian-locale.zip, распаковати у Factorio фолдер
just install   # билд + копирање у игру (оригинали иду у backup/)
just dry-run   # шта би install променио
just check     # покривеност и покварене ознаке
just missing   # плус списак непреведених редова
just translit улаз.cfg излаз.cfg
```

Без [just](https://github.com/casey/just) исто раде скрипте из `tools/`.

Преводе мењати само у `src/` (ћирилица). Ажурирање игре преко Steam-а враћа оригиналне фајлове, тада поново покренути `install.py`.
