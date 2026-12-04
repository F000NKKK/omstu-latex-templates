# OmSTU LaTeX Templates

[![Build](https://github.com/F000NKKK/omstu-latex-templates/actions/workflows/latex.yml/badge.svg?branch=master)](https://github.com/F000NKKK/omstu-latex-templates/actions/workflows/latex.yml)
[![Examples](https://img.shields.io/badge/PDF-examples-blue)](https://github.com/F000NKKK/omstu-latex-templates/releases/latest)
[![Engine](https://img.shields.io/badge/engine-LuaLaTeX-008080)](https://www.luatex.org/)

LaTeX-шаблоны учебных и научных работ Омского государственного технического университета. Поддерживают профиль кафедры АСОИУ и используют [GOST LaTeX Framework](https://github.com/F000NKKK/gost-latex-framework).

[Шаблоны и PDF](#шаблоны) · [Overleaf](#overleaf) · [Локальная сборка](#локальная-сборка) · [Документация](#документация)

## Шаблоны

PDF и автономные ZIP-проекты публикуются после успешной сборки основной ветки. Для скачивания требуется доступ к репозиторию. PDF ниже показывают структуру и оформление шаблонов; поля-заполнители предназначены для замены.

| Работа | Тип | PDF | Overleaf |
| --- | --- | --- | --- |
| ВКР | `Thesis` | [PDF](https://github.com/F000NKKK/omstu-latex-templates/releases/latest/download/thesis-asoiu.pdf) | [ZIP](https://github.com/F000NKKK/omstu-latex-templates/releases/latest/download/thesis-asoiu-overleaf.zip) |
| Курсовая работа | `Coursework` | [PDF](https://github.com/F000NKKK/omstu-latex-templates/releases/latest/download/coursework-asoiu.pdf) | [ZIP](https://github.com/F000NKKK/omstu-latex-templates/releases/latest/download/coursework-asoiu-overleaf.zip) |
| Курсовой проект | `Courseproject` | [PDF](https://github.com/F000NKKK/omstu-latex-templates/releases/latest/download/courseproject-asoiu.pdf) | [ZIP](https://github.com/F000NKKK/omstu-latex-templates/releases/latest/download/courseproject-asoiu-overleaf.zip) |
| Лабораторная работа | `Lab` | [PDF](https://github.com/F000NKKK/omstu-latex-templates/releases/latest/download/lab-asoiu.pdf) | [ZIP](https://github.com/F000NKKK/omstu-latex-templates/releases/latest/download/lab-asoiu-overleaf.zip) |
| РГР | `Calculation` | [PDF](https://github.com/F000NKKK/omstu-latex-templates/releases/latest/download/calculation-asoiu.pdf) | [ZIP](https://github.com/F000NKKK/omstu-latex-templates/releases/latest/download/calculation-asoiu-overleaf.zip) |
| Практика | `Practice` | [PDF](https://github.com/F000NKKK/omstu-latex-templates/releases/latest/download/practice-asoiu.pdf) | [ZIP](https://github.com/F000NKKK/omstu-latex-templates/releases/latest/download/practice-asoiu-overleaf.zip) |
| НИР | `Research` | [PDF](https://github.com/F000NKKK/omstu-latex-templates/releases/latest/download/research-asoiu.pdf) | [ZIP](https://github.com/F000NKKK/omstu-latex-templates/releases/latest/download/research-asoiu-overleaf.zip) |

**Демонстрационный отчёт:** [ЛР № 2 по ТАУ (PDF)](https://github.com/F000NKKK/omstu-latex-templates/releases/latest/download/lab-02.pdf) · [исходник](examples/lab-02.tex). Пример содержит формулы, таблицу, структурную схему, график и листинг.

[Все сборки](https://github.com/F000NKKK/omstu-latex-templates/releases).

## Overleaf

1. Скачайте ZIP нужного шаблона из таблицы.
2. Создайте проект через **New Project → Upload Project**.
3. Выберите **LuaLaTeX** и главный файл `main.tex`.
4. Заполните `config/metadata.tex` и отредактируйте файлы в `content/`.

## Локальная сборка

**Требования:** Git, TeX Live с LuaLaTeX и latexmk, Python 3.

```bash
git clone --recurse-submodules https://github.com/F000NKKK/omstu-latex-templates.git
cd omstu-latex-templates
latexmk -lualatex -halt-on-error main.tex
```

Выберите тип документа и профиль:

```latex
\documentclass[type=Thesis,profile=asoiu]{omstu-report}
\input{config/metadata}
\ReportBuild
```

Профили: `omstu` — общие настройки университета; `asoiu` — настройки кафедры АСОИУ.

### CLI

```bash
python3 core/tools/project.py build --type Thesis --profile asoiu
python3 core/tools/project.py export --type Lab --profile asoiu
```

Результаты сохраняются в `dist/`. Экспорт включает все файлы для самостоятельной сборки в Overleaf.

## Документация

- [Нормативные требования](docs/requirements.md)
- [Настройка и API](docs/api.md)
- [Структура проекта](docs/architecture.md)
- [API фреймворка](https://github.com/F000NKKK/gost-latex-framework/blob/master/docs/api.md)
- [Результаты CI](https://github.com/F000NKKK/omstu-latex-templates/actions/workflows/latex.yml)

## Область применения

Шаблоны предназначены для подготовки учебных документов; состав работ и формы согласуются с заданием и актуальными требованиями кафедры. Подписанные бланки задания и отзыва можно включать из `config/assignment.pdf` и `config/review.pdf`. Текстовые заготовки не являются официальными бланками.
