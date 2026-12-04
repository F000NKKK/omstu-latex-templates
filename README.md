# OmSTU LaTeX Templates — portable Overleaf snapshot

Этот снимок содержит закреплённое ядро без Git submodule. Исходники расширения: master. Ядро: https://github.com/F000NKKK/gost-latex-framework/commit/1dd6e0e730c516a7e8949d0ac23f451d8f06daed

Загрузите ZIP этой ветки в Overleaf, выберите LuaLaTeX и main.tex. Тип и профиль — параметры documentclass в main.tex, реквизиты — config/metadata.tex. Общие заготовки находятся в core/content/; собственные файлы content/ переопределяют их. Встроенный инструмент python3 core/tools/project.py export --type Thesis материализует заготовки в автономный ZIP.

Не редактируйте snapshot ради изменений фреймворка: мастер-ветки двух репозиториев остаются источником истины. Сборка не подтверждает полное соответствие нормативам.
