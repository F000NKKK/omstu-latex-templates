# Интерфейс для генераторов

Универсальный контракт определён в [ядре](https://github.com/F000NKKK/gost-latex-framework/blob/master/docs/api.md). В расширении нет собственного реестра, типов или API метаданных.

Выбор: `\documentclass[type=Thesis,profile=asoiu]{omstu-report}`. Далее `\input{config/metadata}` и `\ReportBuild`. Поля задаются через `\ReportSetup{...}`; пользовательские значения LaTeX должны экранироваться при генерации из обычного текста. Локальные content/*.tex перекрывают одноимённые общие заготовки. Официальные config/assignment.pdf и config/review.pdf имеют приоритет над текстовыми заготовками.

Для приложения: `python3 core/tools/project.py export --type Thesis --profile asoiu --out dist` или `build`. Состав страниц и типы определяются ядром; ОмГТУ лишь расширяет Coursework страницей отзыва, оценочными полями и специфическим титульником. Courseproject наследует это изменение. Профиль asoiu добавляет кафедральные значения и правила пагинации/интервала.
