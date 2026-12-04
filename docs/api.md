# Настройка документов

```latex
\documentclass[type=Thesis,profile=asoiu]{omstu-report}
\input{config/metadata}
\ReportBuild
```

Реквизиты задаются через `\ReportSetup{...}`. Значения полей содержат LaTeX; при генерации из обычного текста экранируйте специальные символы. Полный перечень полей и команд: [API фреймворка](https://github.com/F000NKKK/gost-latex-framework/blob/master/docs/api.md).

Файлы `content/*.tex` переопределяют стандартные страницы. PDF-бланки `config/assignment.pdf` и `config/review.pdf` имеют приоритет над текстовыми заготовками.

Тип `Coursework` и его производные включают страницу отзыва. Профиль `asoiu` задаёт кафедральные реквизиты, интервал и отображение номеров страниц.

Для автоматизации используйте CLI:

```bash
python3 core/tools/project.py export --type Thesis --profile asoiu --out dist
python3 core/tools/project.py build --type Thesis --profile asoiu --out dist
```

Для ВКР поле `supervisor` и `reviewer` заполняются полными ФИО. `consultants` может содержать дополнительные строки `\ReportDatedSignatureRow{должность}{ФИО}`. Для практики доступны `practice-name` и `department-supervisor`. Поле `code` содержит только шифр, без слова «Шифр».
