# OmSTU LaTeX templates

Расширение [GOST LaTeX framework](https://github.com/F000NKKK/gost-latex-template) для ОмГТУ и АСОИУ. Ядро закреплено git submodule, собственные стили лежат в profiles/. Нет копий общего оформления.

## Запуск

```sh
git clone --recurse-submodules https://github.com/F000NKKK/omstu-latex-templates.git
cd omstu-latex-templates
latexmk -lualatex -halt-on-error main.tex
```

Оба репозитория приватные: требуется доступ к обоим. `config/document-type.tex` выбирает тип, `config/metadata.tex` — реквизиты, `content/` — общие части. Отдельные каталоги создаются только для уникальных материалов.

| Тип | Состав |
|---|---|
| Thesis | ПЗ, задание, реферат, содержание, основная часть, источники, приложения; допуск и нормоконтроль |
| Coursework / Courseproject | ПЗ, задание, отзыв, реферат, содержание, основная часть, источники, приложения |
| Lab / Calculation | Титульник, содержание, основная часть и выводы |
| Practice | Общий каркас отчёта, уточнить требования программы практики |
| Research | Общий отчёт с рефератом |

## Overleaf

Git submodules могут не подгружаться при синхронизации. Надёжный способ: `python tools/export.py Thesis` (или другой тип), затем загрузить полученный ZIP из dist/ в Overleaf. Main document: main.tex; Compiler: LuaLaTeX. В ZIP уже вложено закреплённое ядро. После обновления зависимости выполните экспорт заново.

## Расширение

`profiles/omstu.sty` — реквизиты; `profiles/asoiu.sty` — кафедральные правила; `profiles/document-types.sty` — состав страниц; `components/` — общие титульники и сборка. `profiles/lab-legacy.sty` опционально воспроизводит поля и нумерацию старых лабораторных, а не требования кафедры 2026 года. См. docs/requirements.md. Заготовки официальных подписных бланков нужно заменять утверждёнными PDF. Проверка сборки и нормоконтроль ещё необходимы.

## Демонстрация и CI

`examples/lab-02.tex` — самостоятельный пример на данных первого задания ЛР2: таблица, TikZ-схема, расчёт, аналитический график, листинг. Не копия полного исходного отчёта. Из корня: `latexmk -lualatex -halt-on-error examples/lab-02.tex`.

GitHub Actions проверяет 7 типов документов. Для доступа к приватному submodule при необходимости создайте repository secret `CORE_READ_TOKEN` (fine-grained PAT с Contents: Read-only на оба репозитория). Не добавляйте токен в файлы.

## Готовая ветка Overleaf

[Скачать ZIP ветки overleaf](https://github.com/F000NKKK/omstu-latex-templates/archive/refs/heads/overleaf.zip). В ней включено ядро. Исходной веткой остаётся master. Снимок обновляется отдельно; используйте tools/export.py для экспорта последней локальной версии.

## Наследование и минимальный вход

```latex
\documentclass[type=Thesis,profile=asoiu]{omstu-report}
\input{config/metadata}
\OmstuBuild
```

Типы наследуют состав страниц, профили наследуют правила оформления. См. [архитектуру и API](docs/architecture.md). В стандартном main.tex выбор типа вынесен в config/document-type.tex для совместимости с экспортом.
