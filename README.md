# OmSTU LaTeX Templates

Расширение [GOST LaTeX Framework](https://github.com/F000NKKK/gost-latex-framework), не второй фреймворк. Универсальные типы, наследование, метаданные, страницы, сборка и экспорт находятся исключительно в ядре. Здесь — профиль ОмГТУ, профиль АСОИУ, университетский титульник и отличие курсовой (отзыв/баллы), примеры и нормативные источники.

## Запуск

```sh
git clone --recurse-submodules https://github.com/F000NKKK/omstu-latex-templates.git
cd omstu-latex-templates
latexmk -lualatex -halt-on-error main.tex
```

```latex
\documentclass[type=Thesis,profile=asoiu]{omstu-report}
\input{config/metadata}
\ReportBuild
```

Типы: Report, ExplanatoryNote, Thesis, Coursework, Courseproject, Lab, Calculation, Practice, Research. Профили: omstu, asoiu (наследует omstu, который наследует gost). `omstu-report.cls` — тонкая обёртка ядра. Без дублирования реестров или сборщика. Оформление изменяется профилем, содержимое — локальными файлами content/ и метаданными. Если локального файла нет, используется core/content/.

## Overleaf и генераторы

`python3 core/tools/project.py export --type Thesis --profile asoiu` создаёт самостоятельный ZIP в dist/ и материализует общие заготовки. `python3 core/tools/project.py build --type Thesis` собирает PDF. Инструмент читает report-project.json, одинаковый для любого расширения. В Overleaf импортируйте ZIP, выберите LuaLaTeX и main.tex. [Готовый снимок overleaf](https://github.com/F000NKKK/omstu-latex-templates/archive/refs/heads/overleaf.zip) содержит ядро без submodule; master — источник разработки.

При обновлении переименованной зависимости: `git submodule sync --recursive && git submodule update --init --recursive`. Ядро публичное; CI использует стандартный GITHUB_TOKEN для доступа к текущему репозиторию, дополнительный секрет CORE_READ_TOKEN не нужен. Если ядро снова станет приватным, потребуется отдельная настройка доступа. Снимок overleaf содержит ядро и не требует доступа к зависимости.

[Нормативная база](docs/requirements.md) · [API](docs/api.md) · [Архитектура](docs/architecture.md). Пример `examples/lab-02.tex` показывает формулы, таблицы и аналитический график. Официальные формы задания и отзыва загружайте отдельно. Полный нормоконтроль не заменяется успешной сборкой.
