# Структура проекта

| Путь | Назначение |
| --- | --- |
| `core/` | Версия GOST LaTeX Framework (Git submodule) |
| `omstu-report.cls` | Класс учебных документов |
| `profiles/omstu.sty` | Профиль университета |
| `profiles/asoiu.sty` | Профиль кафедры АСОИУ |
| `profiles/omstu-report.sty` | Регистрация университетского расширения |
| `components/titlepage.tex` | Титульная форма |
| `config/metadata.tex` | Реквизиты работы |
| `content/` | Содержимое и локальные переопределения |
| `examples/` | Демонстрационные документы |
| `report-project.json` | Конфигурация CLI |

Профиль `asoiu` наследует `omstu`, а `omstu` — `gost`. Профиль применяется до типа документа и пользовательских метаданных. Общие страницы подгружаются из ядра при отсутствии одноимённого локального файла.

Для обновления зависимости выполните `git submodule update --init --recursive`. Для разработки расширений см. [API фреймворка](https://github.com/F000NKKK/gost-latex-framework/blob/master/docs/api.md).
