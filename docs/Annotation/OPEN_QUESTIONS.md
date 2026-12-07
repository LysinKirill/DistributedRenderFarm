# Аннотация КП: вопросы и принятые решения

Обновлено: 06.12.2026. Файл для Кирилла: что я решал сам и что уточнили.

## Закрытые вопросы

1. **Номер группы: МБРАПС261** - подставлен в документ и в имя файла
   (`Лысин_Кирилл_Сергеевич_МБРАПС261_Курсовая_Аннотация.pdf`).
2. **Направление подготовки: Бэкенд-разработка и архитектура программных
   систем** (по решению Кирилла от 06.12 код направления и форма обучения
   в документ не включаются).
3. **«Дата подготовки документа»** - взята из самого задания (обязательные сведения:
   ФИО, группа, направление, тема, руководитель, дата подготовки). Стоит 06.12.2026 -
   дата генерации документа; перед сдачей можно обновить, если будешь сдавать позже
   (перегенерация: `.venv/bin/python scripts/generate_annotation.py`).
4. **Аннотация переписана под личную часть проекта** (замечание от 06.12). Ранее текст
   описывал всю командную систему; теперь фокус - ядро API и модель данных (что
   соответствует и личной теме из заявления). Общая ферма остаётся только как объект
   исследования и контекст актуальности.

## Оставшиеся вопросы

1. **C++ и Go в «Инструментарии».** Не упомянул их сознательно (распределение языков
   по подсистемам не зафиксировано в ТЗ). Если хочешь подчеркнуть - добавлю.

## Принятые решения (логика)

- Объём: 210 слов (требование 150-300). Пять элементов идут абзацами: актуальность →
  цель → объект/предмет → инструментарий → результаты.
- Цель - одно предложение с глагола «Разработать», про личную часть (ядро API и
  модель данных), но с указанием обслуживаемого функционала фермы.
- Задач 6 (допустимо 4-6), каждая с глагола действия, все - по личной части:
  анализ → проектирование (модель данных + контракты) → реализация API → реализация
  статуса и отдачи файла → тестирование → документация.
- Ключевые слова: по 7 на язык; термины из названия («рендер», «API», «модель данных»)
  не дублируются. «REST» оставлен как конкретный устоявшийся термин.
- Оформление: A4, Times New Roman 12 pt, полуторный интервал, по ширине,
  нумерация страниц. .docx + .pdf.

## Заготовка английской аннотации (для итогового отчёта)

> Generation of high-quality videos from fractal animations requires substantial
> computational resources, so such workloads are processed on distributed farms:
> frames are rendered by multiple independent compute nodes. The central element of
> such a system is its core API: it accepts requests, stores the state of tasks and
> compute nodes, distributes the work, and is responsible for data integrity under
> node failures. The quality of the core design and its data model determines the
> reliability of the entire farm, and similar mechanisms of reliable task submission
> and execution are in demand in cloud platforms and batch data processing systems.
>
> The goal of this work is to develop a prototype of the core API and data model of a
> distributed render farm that support task submission, execution monitoring, and
> delivery of the final result.
>
> The object of the study is a distributed video rendering system. The subject of the
> study is the architecture of the core API and its data model: the storage structure
> for jobs, subtasks, compute nodes and task attempts, REST contracts for task
> submission and monitoring, and mechanisms of atomic task creation and status
> aggregation.
>
> The project uses Python with the FastAPI framework and the PostgreSQL relational
> DBMS; interaction with other farm subsystems is defined through Protocol Buffers
> contracts. Applied methods include relational database design, transactional data
> processing, and automated testing, including integration tests and concurrent access
> checks.
>
> Expected results: a working prototype of the core with REST endpoints for task
> submission, monitoring and result download, a database schema with migrations, an
> OpenAPI specification, a set of automated tests, and technical documentation.

(~200 слов, укладывается в 150-200 для отчёта)
