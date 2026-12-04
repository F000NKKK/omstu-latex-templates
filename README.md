# OmSTU templates — portable Overleaf snapshot

Собранная копия master с включённым ядром. Источники: master cec3686741257c5ec592a5c58c12a1fbab1c88a5, core 1fc6c229abef162bc784061250bea44fc3beb5f4. Редактируйте framework в master, этот снимок предназначен для Overleaf.

Компилятор LuaLaTeX, главный файл main.tex. Тип работы — config/document-type.tex, реквизиты — config/metadata.tex, содержание — content/. Пример: examples/lab-02.tex.

Минимальный вход: `\documentclass[type=Thesis,profile=asoiu]{omstu-report}` + `\input{config/metadata}` + `\OmstuBuild` (каждая команда на своей строке). См. docs/architecture.md. Подписанные официальные бланки загружаются отдельно. Снимок обновляется отдельно от master.
