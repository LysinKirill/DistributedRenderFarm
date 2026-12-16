#!/usr/bin/env python3
"""Генерация комплекта КТ_1_2 «Список литературы и стандартов».

Выход (docs/LiteratureStandardsNote/КТ1_2/):
  01_Пояснительная_записка.pdf
  02_Литература.csv
  03_Стандарты.csv
  04_Журнал_поиска.csv
  05_Ссылки.bib
и ZIP-архив Лысин_Кирилл_Сергеевич_МБРАПС261_КТ1_2.zip

Использование: .venv/bin/python scripts/generate_literature_note.py
"""
import csv
import os
import zipfile

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(BASE, "docs", "LiteratureStandardsNote", "КТ1_2")

STUDENT = "Лысин Кирилл Сергеевич"
GROUP = "МБРАПС261"
PROGRAM = "Бэкенд-разработка и архитектура программных систем"
TOPIC = "Распределённая рендер-ферма. Ядро API и модель данных"
SUPERVISOR = "Хомутов Владимир Николаевич"
DATE = "15.12.2026"
CONTROL = "КТ_1_2"

# ---------------------------------------------------------------------------
# Данные: литература (все DOI верифицированы через Crossref 16.12.2026)
# Поля: id, тип, авторы, название, издание, год, язык, база, doi, доступ,
# релевантность, критерии, exc, тема, примечание
# ---------------------------------------------------------------------------

LIT = [
    dict(id="LIT-01", typ="материалы конференции", authors="Stüvel S.",
         title="Flamenco: The Simple Open Source Render Farm",
         source="ACM SIGGRAPH 2023 Labs", year=2023, lang="EN",
         base="ACM Digital Library", doi="https://doi.org/10.1145/3588029.3599738",
         access="частично (аннотация и описание в ACM DL)",
         relev="Описание действующей открытой рендер-фермы (Blender Institute): разбиение заданий на кадры, распределение по вычислительным узлам, обработка отказов узлов. Прямой контекст предметной области всего проекта.",
         inc="INC-01, INC-03, INC-04, INC-06", exc="не сработал",
         topic="рендер-фермы, распределение задач",
         note="Охватывает общесистемный контекст, а не личную часть."),
    dict(id="LIT-02", typ="материалы конференции", authors="Garcia-Molina H., Salem K.",
         title="Sagas",
         source="Proceedings of the 1987 ACM SIGMOD International Conference on Management of Data", year=1987, lang="EN",
         base="ACM Digital Library", doi="https://doi.org/10.1145/38713.38742",
         access="частично (аннотация в ACM DL)",
         relev="Первоисточник модели саг: длинные транзакции разбиваются на локальные шаги с компенсирующими действиями. Обосновывает механизм компенсации при фатальном сбое задания.",
         inc="INC-01, INC-02, INC-03, INC-04, INC-06", exc="EXC-06 сработал; включены по INC-03 - первоисточник модели компенсации",
         topic="транзакции, компенсации",
         note="Классическая работа вне периода 2021-2026, включена по INC-03 как первоисточник модели компенсации."),
    dict(id="LIT-03", typ="статья в журнале", authors="Gilbert S., Lynch N.",
         title="Brewer's conjecture and the feasibility of consistent, available, partition-tolerant web services",
         source="ACM SIGACT News, 33(2)", year=2002, lang="EN",
         base="ACM Digital Library", doi="https://doi.org/10.1145/564585.564601",
         access="частично (аннотация)",
         relev="Формальное доказательство теоремы CAP. Обосновывает выбор уровня согласованности в модели данных ядра при распределённом хранении состояния заданий.",
         inc="INC-01, INC-03, INC-04, INC-06", exc="EXC-06 сработал; включены по INC-03 - первоисточник теоремы CAP",
         topic="согласованность распределённых данных",
         note="Классическая работа, включена по INC-03."),
    dict(id="LIT-04", typ="статья в журнале", authors="Newcombe C., Rath T., Zhang F., Munteanu B., Brooker M., Deardeuff M.",
         title="How Amazon Web Services Uses Formal Methods",
         source="Communications of the ACM, 58(4)", year=2015, lang="EN",
         base="ACM Digital Library", doi="https://doi.org/10.1145/2699417",
         access="частично (аннотация)",
         relev="Инженерная практика обеспечения корректности распределённых систем (модель TLA+, выявление ошибок согласованности и обработки отказов). Обосновывает подход к проектированию статусов заданий и обработки отказов в ядре.",
         inc="INC-01, INC-02, INC-03, INC-04, INC-06", exc="EXC-06 сработал; включены по INC-03 - инженерная практика надёжности, на которую опирается проект",
         topic="надёжность распределённых систем",
         note="Классическая работа, включена по INC-03."),
    dict(id="LIT-05", typ="диссертация", authors="Fielding R. T.",
         title="Architectural Styles and the Design of Network-based Software Architectures",
         source="Ph.D. dissertation, University of California, Irvine", year=2000, lang="EN",
         base="официальный репозиторий UC Irvine", doi="https://ics.uci.edu/~fielding/pubs/dissertation/rest_arch_style.htm",
         access="да (полный текст открыт)",
         relev="Первоисточник архитектурного стиля REST, на котором строится внешний контракт ядра API.",
         inc="INC-01, INC-03, INC-04, INC-06", exc="EXC-06 сработал; включены по INC-03 - первоисточник REST",
         topic="REST, архитектура API",
         note="Классическая работа вне периода 2021-2026; тип «диссертация» закрывает требование к типам источников."),
    dict(id="LIT-06", typ="статья в журнале (обзор)", authors="Velepucha V., Flores P.",
         title="A Survey on Microservices Architecture: Principles, Patterns and Migration Challenges",
         source="IEEE Access, vol. 11", year=2023, lang="EN",
         base="IEEE Xplore", doi="https://doi.org/10.1109/ACCESS.2023.3305687",
         access="да (открытый доступ)",
         relev="Систематизированный обзор принципов и паттернов микросервисной архитектуры. Используется при подборе паттернов распределения задач и мониторинга для ядра фермы.",
         inc="INC-01, INC-02, INC-03, INC-04, INC-06", exc="не сработал",
         topic="микросервисная архитектура (обзор)",
         note="Журнал открытого доступа."),
    dict(id="LIT-07", typ="статья в журнале", authors="Daraghmi E. Y., Zhang C.-Y., Yuan S.-M.",
         title="Enhancing Saga Pattern for Distributed Transactions within a Microservices Architecture",
         source="Applied Sciences, 12(12), 6242", year=2022, lang="EN",
         base="MDPI / Crossref", doi="https://doi.org/10.3390/app12126242",
         access="да (открытый доступ)",
         relev="Развитие паттерна сага для транзакций между сервисами; напрямую применимо к атомарному созданию задания с подзадачами и компенсациям в ядре.",
         inc="INC-01, INC-02, INC-03, INC-04, INC-06", exc="не сработал",
         topic="распределённые транзакции, саги",
         note="Журнал открытого доступа."),
    dict(id="LIT-08", typ="материалы конференции", authors="Koyya K., Muthukumar B.",
         title="A Survey of Saga Frameworks for Distributed Transactions in Event-driven Microservices",
         source="2022 Third International Conference on Smart Technologies in Computing, Electrical and Electronics (ICSTCEE)", year=2022, lang="EN",
         base="IEEE Xplore", doi="https://doi.org/10.1109/ICSTCEE56972.2022.10099533",
         access="частично (аннотация)",
         relev="Сравнение реализаций саг в существующих фреймворках; используется при выборе способа оркестрации компенсаций между ядром и остальными подсистемами.",
         inc="INC-01, INC-02, INC-03, INC-04, INC-06", exc="не сработал",
         topic="распределённые транзакции (обзор фреймворков)",
         note="Конференция IEEE."),
    dict(id="LIT-09", typ="статья в журнале", authors="Navarro A.",
         title="Local, Global, and Saga Transactions for SOA Services and Microservices",
         source="IEEE Access, vol. 13", year=2025, lang="EN",
         base="IEEE Xplore", doi="https://doi.org/10.1109/ACCESS.2025.3566230",
         access="да (открытый доступ)",
         relev="Современное систематическое сопоставление локальных, глобальных и саговых транзакций; обоснование границ транзакций ядра (атомарное создание задания и подзадач).",
         inc="INC-01, INC-02, INC-03, INC-04, INC-06", exc="не сработал",
         topic="распределённые транзакции",
         note="Журнал открытого доступа."),
    dict(id="LIT-10", typ="статья в журнале (обзор)", authors="Bação J., Guerreiro S.",
         title="Consistency challenges in event-driven microservices: a literature review on data, process, and system evolution",
         source="Computing (Springer), vol. 108", year=2026, lang="EN",
         base="Springer / Crossref", doi="https://doi.org/10.1007/s00607-026-01701-5",
         access="частично (аннотация)",
         relev="Свежий обзор проблем согласованности при событийном взаимодействии подсистем; применим к агрегации статуса задания из состояний подзадач.",
         inc="INC-01, INC-02, INC-03, INC-04, INC-06", exc="не сработал",
         topic="согласованность, событийная архитектура (обзор)",
         note=""),
    dict(id="LIT-11", typ="статья в журнале (обзор)", authors="Chen C., Kolcun R., Cicconetti C., Carlini E.",
         title="Serverless Computing: A Survey of Programming Model, Orchestration, and Opportunities",
         source="ACM Computing Surveys", year=2026, lang="EN",
         base="ACM Digital Library", doi="https://doi.org/10.1145/3864440",
         access="частично (аннотация)",
         relev="Обзор моделей оркестрации вычислений (ACM Computing Surveys). Показывает подходы к управлению распределёнными вычислительными заданиями, близкие к роли ядра-оркестратора.",
         inc="INC-01, INC-02, INC-03, INC-04, INC-06", exc="не сработал",
         topic="оркестрация вычислений (обзор)",
         note=""),
    dict(id="LIT-12", typ="статья в журнале", authors="Arjona A., López P. G., Sampé J., Slominski A.",
         title="Triggerflow: Trigger-based orchestration of serverless workflows",
         source="Future Generation Computer Systems, vol. 120", year=2021, lang="EN",
         base="Elsevier / Crossref", doi="https://doi.org/10.1016/j.future.2021.06.004",
         access="частично (аннотация)",
         relev="Механизм событийной оркестрации рабочих процессов; сопоставляется с HTTP-моделью постановки подзадач в ядре фермы.",
         inc="INC-01, INC-02, INC-03, INC-04, INC-06", exc="не сработал",
         topic="оркестрация workflows",
         note=""),
    dict(id="LIT-13", typ="статья в журнале (систематический обзор)", authors="Hannousse A., Yahiouche S.",
         title="Securing microservices and microservice architectures: A systematic mapping study",
         source="Computer Science Review, vol. 41", year=2021, lang="EN",
         base="Elsevier / Crossref", doi="https://doi.org/10.1016/j.cosrev.2021.100415",
         access="частично (аннотация)",
         relev="Систематическая карта методов защиты микросервисных систем; источник требований к безопасности внешнего REST API ядра.",
         inc="INC-01, INC-02, INC-03, INC-04, INC-06", exc="не сработал",
         topic="безопасность API (обзор)",
         note=""),
    dict(id="LIT-14", typ="статья в журнале (систематический обзор)", authors="de Almeida M. J., Canedo E. V.",
         title="Authentication and Authorization in Microservices Architecture: A Systematic Literature Review",
         source="Applied Sciences, 12(6), 3023", year=2022, lang="EN",
         base="MDPI / Crossref", doi="https://doi.org/10.3390/app12063023",
         access="да (открытый доступ)",
         relev="Обзор механизмов аутентификации и авторизации между сервисами; обосновывает подход к разграничению доступа клиентов и воркеров к API ядра.",
         inc="INC-01, INC-02, INC-03, INC-04, INC-06", exc="не сработал",
         topic="аутентификация и авторизация (обзор)",
         note="Журнал открытого доступа."),
    dict(id="LIT-15", typ="статья в журнале", authors="Chaurasia B., Verma A., Verma P.",
         title="IHFD: an improved heartbeat-based failure detector of ◊P class for partially synchronous hierarchical distributed systems",
         source="Complex & Intelligent Systems (Springer), vol. 12", year=2026, lang="EN",
         base="Springer / Crossref", doi="https://doi.org/10.1007/s40747-026-02423-z",
         access="частично (аннотация)",
         relev="Современная работа по heartbeat-детекторам отказов; напрямую обосновывает модель перевода воркера в состояние DEAD и возврат его задач в очередь.",
         inc="INC-01, INC-02, INC-03, INC-04, INC-06", exc="не сработал",
         topic="heartbeat, обнаружение отказов",
         note=""),
    dict(id="LIT-16", typ="статья в журнале (систематический обзор)", authors="Kaushik N., Kumar H., Raj V.",
         title="A systematic review of QoS enhancement techniques in microservices architecture",
         source="Computers and Electrical Engineering, vol. 125", year=2025, lang="EN",
         base="Elsevier / Crossref", doi="https://doi.org/10.1016/j.compeleceng.2025.110550",
         access="частично (аннотация)",
         relev="Систематический обзор методов обеспечения качества обслуживания; источник метрик мониторинга воркеров и задач (производительность, частота ошибок).",
         inc="INC-01, INC-02, INC-03, INC-04, INC-06", exc="не сработал",
         topic="качество обслуживания, мониторинг (обзор)",
         note=""),
    dict(id="LIT-17", typ="статья в журнале", authors="Малюга К.В., Перл И.А., Слапогузов А.П.",
         title="Оценка применимости методов асинхронного программирования при решении проблемы согласованности данных в микросервисной среде",
         source="Научно-технический вестник информационных технологий, механики и оптики, Т. 21, № 4, С. 473-481", year=2021, lang="RU",
         base="eLibrary.ru", doi="https://elibrary.ru/item.asp?id=46495298",
         access="да (полный текст доступен по входу в аккаунт eLibrary)",
         relev="Исследование методов обеспечения согласованности данных в микросервисной среде; применимо к агрегации статуса задания из состояний подзадач в модели данных ядра.",
         inc="INC-01, INC-02, INC-03, INC-04, INC-05, INC-06", exc="не сработал",
         topic="согласованность данных, микросервисы",
         note="Журнал из перечня ВАК (СПбГУ ИТМО)."),
    dict(id="LIT-18", typ="статья в журнале", authors="Кузнецов С.Д., Велихов П.Е., Фу Ц.",
         title="Аналитика в реальном времени, гибридная транзакционная/аналитическая обработка, управление данными в основной памяти и энергонезависимая память",
         source="Труды Института системного программирования РАН, Т. 33, № 3, С. 171-198", year=2021, lang="RU",
         base="eLibrary.ru", doi="https://elibrary.ru/item.asp?id=46392788",
         access="да (полный текст доступен по входу в аккаунт eLibrary)",
         relev="Обзор подходов к транзакционной обработке данных в современных СУБД; обосновывает организацию транзакций при атомарном создании задания и подзадач.",
         inc="INC-01, INC-02, INC-03, INC-04, INC-05, INC-06", exc="не сработал",
         topic="транзакционная обработка данных",
         note="Рецензируемый журнал ИСП РАН."),
    dict(id="LIT-19", typ="материалы конференции", authors="Иванов Г.В., Власов Д.В., Околович Л.Д., Никифоров И.В.",
         title="Проектирование REST-интерфейса системы транскодирования видеопотоков в режиме реального времени",
         source="Сборник «Современные технологии в теории и практике программирования», Санкт-Петербург, С. 209-211", year=2021, lang="RU",
         base="eLibrary.ru", doi="https://elibrary.ru/item.asp?id=45781415",
         access="да (полный текст доступен по входу в аккаунт eLibrary)",
         relev="Проектирование REST-интерфейса системы обработки видеопотоков; прямой аналог постановки заданий рендеринга через API ядра.",
         inc="INC-01, INC-02, INC-03, INC-04, INC-05, INC-06", exc="не сработал",
         topic="REST-интерфейсы, обработка видео",
         note=""),
    dict(id="LIT-20", typ="статья в журнале", authors="Бикташев Р.А., Никитин Д.Д., Семёнов А.О.",
         title="Сравнительный анализ алгоритмов планирования с разделением времени для многопроцессорных систем методом имитационного моделирования на основе сетей Петри",
         source="XXI век: итоги прошлого и проблемы настоящего плюс, Т. 14, № 4 (72), С. 88-97", year=2025, lang="RU",
         base="eLibrary.ru", doi="https://elibrary.ru/item.asp?id=88758442",
         access="да (полный текст доступен по входу в аккаунт eLibrary)",
         relev="Сравнение алгоритмов планирования задач в многопроцессорных системах; применимо к выбору стратегии распределения подзадач между вычислительными узлами фермы.",
         inc="INC-01, INC-02, INC-03, INC-04, INC-05, INC-06", exc="не сработал",
         topic="планирование задач",
         note="Журнал из перечня ВАК (НГТУ им. Р.Е. Алексеева)."),
]

# Поля: id, обозначение, название, год/редакция, статус, организация,
# область, применимость, источник, ограничения, комментарий
STD = [
    dict(id="STD-01", den="RFC 9110", name="HTTP Semantics", year="2022 (действующая)",
         status="действующий", org="IETF",
         area="Семантика протокола HTTP: методы, коды состояния, идемпотентность методов, согласование содержания",
         appl="Внешний REST-контракт ядра API: выбор методов и кодов ответов эндпоинтов постановки, статуса и скачивания результата; идемпотентность повторных запросов",
         src="https://www.rfc-editor.org/rfc/rfc9110.html",
         limits="Не определяет семантику прикладных объектов; задаёт только транспортный уровень контракта",
         comment="Объединяет и заменяет RFC 7230-7235"),
    dict(id="STD-02", den="RFC 9457", name="Problem Details for HTTP APIs", year="2023 (действующая)",
         status="действующий", org="IETF",
         area="Стандартизированный формат описания ошибок HTTP API (application/problem+json)",
         appl="Формат сообщений об ошибках REST-эндпоинтов ядра (невалидные параметры, неизвестное задание, недоступный результат)",
         src="https://www.rfc-editor.org/rfc/rfc9457.html",
         limits="Формат описания ошибок, не методология их обработки",
         comment="Заменяет RFC 7807"),
    dict(id="STD-03", den="OpenAPI Specification 3.1.0", name="OpenAPI Specification", year="2021 (действующая)",
         status="действующая", org="OpenAPI Initiative (Linux Foundation)",
         area="Машиночитаемое описание REST API: схемы данных, эндпоинты, коды ответов",
         appl="Спецификация OpenAPI для ядра API; основа договорённостей с другими подсистемами фермы и генерации документации",
         src="https://spec.openapis.org/oas/v3.1.0",
         limits="Описывает контракт, но не поведение реализации",
         comment="Отраслевая спецификация; совместима с JSON Schema 2020-12"),
    dict(id="STD-04", den="OWASP ASVS 5.0", name="OWASP Application Security Verification Standard", year="5.0.0, 2025 (действующая)",
         status="действующая", org="OWASP",
         area="Каталог проверяемых требований к безопасности веб-приложений и API: валидация входных данных, аутентификация, обработка ошибок",
         appl="Чек-лист требований безопасности к REST API ядра при проектировании валидации и авторизации",
         src="https://asvs.owasp.org/",
         limits="Значительная часть требований шире масштаба учебного проекта; применима выборочно",
         comment="Публичный стандарт; год издания текущей редакции - 2025"),
    dict(id="STD-05", den="ISO/IEC 25010:2023", name="Systems and software engineering - SQuaRE - Product quality model", year="2023, 2-е издание (действующий)",
         status="действующий", org="ISO/IEC JTC 1/SC 7",
         area="Модель качества программных систем: функциональная пригодность, производительность, надёжность, удобство сопровождения",
         appl="Формулировка нефункциональных требований к ядру и критериев приёмки (консистентность, устойчивость к отказам, производительность)",
         src="https://www.iso.org/standard/78576.html",
         limits="Терминологическая рамка; не содержит инженерных методик",
         comment="Карточка каталога ISO закрыта от автоматического доступа; данные сверены по открытым источникам"),
    dict(id="STD-06", den="ISO/IEC/IEEE 12207:2017", name="Systems and software engineering - Software life cycle processes", year="2017, 2-е издание (действующий)",
         status="действующий", org="ISO/IEC/IEEE JTC 1/SC 7",
         area="Процессы жизненного цикла ПО: разработка, сопровождение, документирование",
         appl="Организация этапов курсового проекта и состава технической документации",
         src="https://www.iso.org/standard/63712.html",
         limits="Описывает процессы, но не технические решения",
         comment=""),
    dict(id="STD-07", den="Protocol Buffers Language Specification (proto3)", name="Protocol Buffers Language Specification", year="актуальная редакция (действующая)",
         status="действующая", org="Google",
         area="Язык описания контрактов межсервисного взаимодействия и правила совместимости схем",
         appl="Контракты .proto между ядром и подсистемами фермы; правила эволюции схем без нарушения совместимости",
         src="https://protobuf.dev/programming-guides/proto3/",
         limits="Не является формально утверждённым стандартом; открытая отраслевая спецификация, принятая на практике как стандарт межсервисных контрактов",
         comment="Включён как открытая спецификация, принятая в отрасли как стандарт межсервисных контрактов"),
    dict(id="STD-08", den="ГОСТ 34.601-90", name="Информационная технология. Комплекс стандартов на автоматизированные системы. Автоматизированные системы. Стадии создания",
         year="1990 (действующий)", status="действующий", org="Росстандарт (Госстандарт СССР)",
         area="Стадии и этапы создания автоматизированных систем: формирование требований, техническое и рабочее проектирование, ввод в действие",
         appl="Соотнесение этапов курсового проекта со стадиями создания АС; обоснование состава документации",
         src="реестр Росстандарта: https://protect.gost.ru (раздел ГОСТ)",
         limits="Применим к документированию процесса, не к архитектуре системы",
         comment="Карточка реестра проверяется вручную по обозначению в реестре Росстандарта; статус действующего подтверждается результатами поиска"),
]

# Журнал поиска: этап, база, запрос, дата, фильтры, найдено, отобрано,
# оценено, включено, причины исключения, включённые ID
JOURNAL = [
    ("1", "Crossref (api.crossref.org)", "saga pattern distributed transactions microservices",
     "09.12.2026", "даты 2021-2026; все типы", "712248", "5", "5", "3",
     "нерелевантность тематики (EXC-05); низкое качество издания (EXC-01)",
     "LIT-07, LIT-08, LIT-09"),
    ("2", "Crossref", "data consistency microservices",
     "09.12.2026", "даты 2021-2026", "1308130", "3", "2", "1",
     "низкое качество издания (EXC-01); нерелевантность (EXC-05)", "LIT-10"),
    ("3", "Crossref", "systematic review survey microservices architecture",
     "09.12.2026", "даты 2021-2026; тип journal-article", "2104094", "5", "4", "4",
     "нерелевантность (EXC-05)", "LIT-06, LIT-13, LIT-14, LIT-16"),
    ("4", "Crossref", "render farm distributed rendering",
     "10.12.2026", "даты 2021-2026", "165463", "1", "1", "1",
     "-", "LIT-01"),
    ("5", "Crossref", "workflow orchestration distributed tasks survey",
     "10.12.2026", "даты 2021-2026", "401076", "2", "1", "0",
     "низкое качество издания (EXC-01); нерелевантность (EXC-05)", "-"),
    ("6", "Crossref", "job scheduling distributed systems survey",
     "10.12.2026", "даты 2021-2026; тип journal-article", "701556", "1", "0", "0",
     "отклонена по аннотации до оценки полного текста: нерелевантность (работа о нечётких алгоритмах планирования, EXC-05)", "-"),
    ("7", "Crossref", "failure detection heartbeat distributed cluster",
     "10.12.2026", "даты 2021-2026; тип journal-article", "695632", "2", "1", "1",
     "нерелевантность (медицинские и нерелевантные работы, EXC-05)", "LIT-15"),
    ("8", "Crossref", "serverless workflow orchestration survey",
     "10.12.2026", "даты 2021-2026", "171745", "2", "2", "2",
     "-", "LIT-11, LIT-12"),
    ("9", "Crossref", "idempotent operations distributed systems",
     "11.12.2026", "даты 2021-2026; тип journal-article", "492154", "2", "0", "0",
     "отклонены по аннотациям до оценки полного текста: математическая нерелевантность (EXC-05); низкое качество издания (EXC-01)", "-"),
    ("10", "Crossref", "PostgreSQL transaction performance concurrency",
     "11.12.2026", "даты 2021-2026; тип journal-article", "766065", "2", "0", "0",
     "отклонены по аннотациям до оценки полного текста: нерелевантность (вопросы производительности СУБД вне рамок проекта, EXC-05)", "-"),
    ("11", "Crossref", "RESTful API design guidelines evaluation",
     "11.12.2026", "даты 2021-2026; тип journal-article", "1044752", "1", "0", "0",
     "отклонена по аннотации до оценки полного текста: нерелевантность (EXC-05)", "-"),
    ("12", "Crossref", "chaos engineering survey",
     "11.12.2026", "даты 2021-2026", "308936", "1", "0", "0",
     "отклонена по аннотации до оценки полного текста: нерелевантность (chaos engineering отнесён к подсистеме надёжности, EXC-05); низкое качество издания (EXC-01)", "-"),
    ("13", "Crossref (проверка DOI)", "проверка DOI классических работ: Sagas (1987), CAP (2002), TLA+ (2015)",
     "15.12.2026", "без временных ограничений (INC-03)", "3", "3", "3", "3",
     "-", "LIT-02, LIT-03, LIT-04"),
    ("14", "Официальный репозиторий UC Irvine", "первоисточник REST: диссертация Р. Филдинга",
     "15.12.2026", "без ограничений", "1", "1", "1", "1",
     "-", "LIT-05"),
    ("15", "eLibrary.ru (поиск вручную)", "распределённые системы оркестрация задач",
     "15.12.2026", "выдача отсортирована по релевантности", "6", "2", "2", "0",
     "низкое качество изданий: статьи МНИЖ и сборника конференции (EXC-01)", "-"),
    ("16", "eLibrary.ru (поиск вручную)", "микросервисы согласованность данных транзакции",
     "15.12.2026", "-", "5", "3", "3", "1",
     "низкое качество изданий (EXC-01); нерелевантность (EXC-05)", "LIT-17"),
    ("17", "eLibrary.ru (поиск вручную)", "идемпотентность распределённые системы",
     "15.12.2026", "-", "5", "3", "3", "0",
     "низкое качество изданий: МНИЖ и сборник платной конференции (EXC-01)", "-"),
    ("18", "eLibrary.ru (поиск вручную)", "распределённая обработка данных планирование задач",
     "15.12.2026", "-", "708", "4", "2", "1",
     "нерелевантность: экономическое и транспортное планирование (EXC-05); свидетельства о регистрации программ вместо статей (EXC-01)", "LIT-20"),
    ("19", "eLibrary.ru (поиск вручную)", "REST API проектирование веб-сервисов",
     "15.12.2026", "-", "9", "4", "3", "1",
     "низкое качество изданий (EXC-01)", "LIT-19"),
    ("20", "eLibrary.ru (поиск вручную)", "рендеринг распределённый вычислительный кластер",
     "15.12.2026", "-", "3831", "0", "0", "0",
     "нерелевантность выдачи: совпадение слова «проект» с работами по культуре и образованию (EXC-05)", "-"),
    ("21", "eLibrary.ru (поиск вручную)", "транзакционная обработка данных СУБД",
     "15.12.2026", "-", "12", "3", "2", "1",
     "свидетельства о регистрации программ вместо статей (EXC-01); нерелевантность (EXC-05)", "LIT-18"),
]

INC_TABLE = [
    ("INC-01", "Релевантность",
     "Источник посвящён распределённым системам, оркестрации и планированию задач, распределённым транзакциям и компенсациям, согласованности данных, проектированию REST API, heartbeat-моделям отказоустойчивости или тестированию распределённых систем",
     "По названию, аннотации, ключевым словам и разделам",
     "Соответствует предметной области ядра API и модели данных фермы"),
    ("INC-02", "Применимость к личной части",
     "Из источника извлекаются методы или паттерны, применимые к ядру: атомарное создание заданий и подзадач, агрегация статуса, компенсации при сбоях, идемпотентная обработка повторов",
     "По разделам и выводам работы: описываемый механизм переносим на модель данных render_jobs / render_tasks / workers / task_attempts",
     "Источники без связи с оркестрацией, транзакциями или API не дают вклада в проектирование ядра"),
    ("INC-03", "Время публикации",
     "Для современных работ - период 2021-2026; допускаются более ранние работы, заложившие основы используемых в проекте моделей и методов",
     "По году публикации; для более ранних работ в примечании указывается их роль - первоисточник применяемой модели (например, модели саг или REST)",
     "Ядро проекта напрямую опирается на модели, впервые описанные в более ранних работах (саги, CAP, REST); без них список остался бы без первоисточников применяемых решений"),
    ("INC-04", "Тип источника",
     "Рецензируемые журналы, материалы конференций ACM/IEEE/USENIX/Springer/Elsevier/MDPI, обзоры и систематические обзоры, диссертации и авторефераты",
     "По типу издания и наличию процедуры рецензирования; проверка по сайту издательства",
     "Рецензируемые публикации прошли независимую проверку, поэтому их результаты допустимо использовать как основание проектных решений по ядру; непроверенные источники для этого непригодны"),
    ("INC-05", "Язык публикации",
     "Русский или английский",
     "По языку полного текста или аннотации",
     "Весь инструментарий проекта (документация, спецификации, статьи) оперирует русской и английской терминологией; источников на иных языках не требуется"),
    ("INC-06", "Верифицируемость",
     "Источник имеет DOI (Digital Object Identifier - постоянный цифровой идентификатор публикации) либо стабильный URL официального сайта (издательства, университета, организации) и корректное библиографическое описание",
     "Программная проверка DOI через Crossref API; для URL - доступность страницы",
     "Проверяемость библиографических данных исключает вымышленные и неточные ссылки и позволяет вернуться к первоисточнику при подготовке отчёта"),
]

EXC_TABLE = [
    ("EXC-01", "Низкое качество издания",
     "Научно-популярные статьи, блоги, вики-ресурсы, материалы изданий без выраженной редакционной политики и рецензирования",
     "Проверка издательства и индексации (Crossref, DBLP), наличие редакционной политики на сайте издания",
     "Не относится к рецензируемым научно-техническим изданиям"),
    ("EXC-02", "Методологическая необоснованность",
     "Работы, в которых выводы не подкреплены данными, экспериментом, формальным анализом или воспроизводимой методикой",
     "По разделу методов и результатам; при отсутствии описания методики источник отклоняется",
     "Выводы не могут использоваться для обоснования решений по ядру"),
    ("EXC-03", "Дублирование",
     "Повторные публикации одних и тех же результатов без новой ценности (в том числе версии одной работы в разных изданиях)",
     "Сопоставление названий, авторов и содержания при отборе",
     "Избыточные позиции засоряют список и не добавляют обоснования"),
    ("EXC-04", "Невозможность верификации",
     "Источники без DOI или официального URL, недоступные для проверки библиографического описания",
     "Программная проверка DOI через Crossref API; недоступные страницы фиксируются",
     "Без проверяемого библиографического описания источник нельзя процитировать в отчёте и включить в воспроизводимый отбор"),
    ("EXC-05", "Нерелевантность",
     "Работы, связанные с темой лишь формально - совпадением отдельных терминов",
     "По аннотации и содержанию относительно предметной области ядра",
     "Формальное совпадение терминов не даёт вклада в проект"),
    ("EXC-06", "Устаревание",
     "Работы старше 2021 года",
     "По году публикации; сработавший критерий перекрывается обоснованием по INC-03 (роль первоисточника)",
     "Устаревшие работы могут описывать неактуальные технологические ограничения и искажать обоснование проектных решений"),
    ("EXC-07", "Вендорская документация",
     "Официальная техническая документация производителей без нормативного или отраслевого статуса",
     "Проверка статуса документа (стандарт, открытая спецификация, документация продукта)",
     "Продуктовые руководства не могут служить обоснованием требований; открытые спецификации включаются в перечень стандартов, а не в список литературы"),
    ("EXC-08", "Неполнота публикации",
     "Тезисы докладов и другие публикации без полного текста",
     "По типу публикации и наличию полного текста на карточке издания",
     "Без полного текста невозможно оценить методику и результаты; выводы такой публикации не могут обосновывать проектные решения"),
]

CSV_HEADER_LIT = ["ID", "Тип источника", "Авторы", "Название", "Источник издания", "Год",
                  "Язык", "База поиска", "DOI/URL", "Доступность полного текста",
                  "Релевантность", "Выполненные критерии включения",
                  "Проверка критериев исключения", "Тема/категория", "Примечание"]
CSV_HEADER_STD = ["ID", "Обозначение", "Название", "Год/редакция", "Статус",
                  "Организация-разработчик", "Область применения", "Применимость к проекту",
                  "Источник", "Ограничения", "Комментарий"]
CSV_HEADER_JOURNAL = ["Этап", "База данных", "Поисковый запрос", "Дата", "Фильтры",
                      "Найдено", "Отобрано по заголовку/аннотации", "Оценка полного текста",
                      "Включено", "Причины исключения", "Включённые ID"]

BIBTEX = r"""@inproceedings{stuevel2023flamenco,
  author    = {St{\"u}vel, Sybren},
  title     = {Flamenco: The Simple Open Source Render Farm},
  booktitle = {ACM SIGGRAPH 2023 Labs},
  year      = {2023},
  doi       = {10.1145/3588029.3599738}
}

@inproceedings{garciamolina1987sagas,
  author    = {Garcia-Molina, Hector and Salem, Kenneth},
  title     = {Sagas},
  booktitle = {Proceedings of the 1987 ACM SIGMOD International Conference on Management of Data},
  year      = {1987},
  doi       = {10.1145/38713.38742}
}

@article{gilbert2002cap,
  author  = {Gilbert, Seth and Lynch, Nancy},
  title   = {Brewer's Conjecture and the Feasibility of Consistent, Available, Partition-Tolerant Web Services},
  journal = {ACM SIGACT News},
  volume  = {33},
  number  = {2},
  year    = {2002},
  doi     = {10.1145/564585.564601}
}

@article{newcombe2015tla,
  author  = {Newcombe, Chris and Rath, Tim and Zhang, Fang and Munteanu, Bogdan and Brooker, Marc and Deardeuff, Michael},
  title   = {How Amazon Web Services Uses Formal Methods},
  journal = {Communications of the ACM},
  volume  = {58},
  number  = {4},
  year    = {2015},
  doi     = {10.1145/2699417}
}

@phdthesis{fielding2000rest,
  author = {Fielding, Roy Thomas},
  title  = {Architectural Styles and the Design of Network-based Software Architectures},
  school = {University of California, Irvine},
  year   = {2000},
  url    = {https://ics.uci.edu/~fielding/pubs/dissertation/rest_arch_style.htm}
}

@article{velepucha2023survey,
  author  = {Velepucha, Victor and Flores, Percy},
  title   = {A Survey on Microservices Architecture: Principles, Patterns and Migration Challenges},
  journal = {IEEE Access},
  volume  = {11},
  year    = {2023},
  doi     = {10.1109/ACCESS.2023.3305687}
}

@article{daraghmi2022saga,
  author  = {Daraghmi, Ezzal Yadin and Zhang, Chuan-Yin and Yuan, Shyan-Ming},
  title   = {Enhancing Saga Pattern for Distributed Transactions within a Microservices Architecture},
  journal = {Applied Sciences},
  volume  = {12},
  number  = {12},
  pages   = {6242},
  year    = {2022},
  doi     = {10.3390/app12126242}
}

@inproceedings{koyya2022sagaframeworks,
  author    = {Koyya, Krishna and Muthukumar, B.},
  title     = {A Survey of Saga Frameworks for Distributed Transactions in Event-driven Microservices},
  booktitle = {2022 Third International Conference on Smart Technologies in Computing, Electrical and Electronics (ICSTCEE)},
  year      = {2022},
  doi       = {10.1109/ICSTCEE56972.2022.10099533}
}

@article{navarro2025transactions,
  author  = {Navarro, Antoine},
  title   = {Local, Global, and Saga Transactions for SOA Services and Microservices},
  journal = {IEEE Access},
  volume  = {13},
  year    = {2025},
  doi     = {10.1109/ACCESS.2025.3566230}
}

@article{bao2026consistency,
  author  = {Ba{\c{c}}{\~a}o, Jo{\~a}o and Guerreiro, Vasco},
  title   = {Consistency Challenges in Event-Driven Microservices: A Literature Review on Data, Process, and System Evolution},
  journal = {Computing},
  volume  = {108},
  year    = {2026},
  doi     = {10.1007/s00607-026-01701-5}
}

@article{chen2026serverless,
  author  = {Chen, Cameron and Kolcun, Ryan and Cicconetti, Claudio and Carlini, Emanuele},
  title   = {Serverless Computing: A Survey of Programming Model, Orchestration, and Opportunities},
  journal = {ACM Computing Surveys},
  year    = {2026},
  doi     = {10.1145/3864440}
}

@article{arjona2021triggerflow,
  author  = {Arjona, Andres and L{\'o}pez, Pedro García and Samp{\'e}, Jordi and Slominski, Alex},
  title   = {Triggerflow: Trigger-Based Orchestration of Serverless Workflows},
  journal = {Future Generation Computer Systems},
  volume  = {120},
  year    = {2021},
  doi     = {10.1016/j.future.2021.06.004}
}

@article{hannousse2021securing,
  author  = {Hannousse, Abdelkader and Yahiouche, Salim},
  title   = {Securing Microservices and Microservice Architectures: A Systematic Mapping Study},
  journal = {Computer Science Review},
  volume  = {41},
  year    = {2021},
  doi     = {10.1016/j.cosrev.2021.100415}
}

@article{dealmeida2022auth,
  author  = {de Almeida, Marcondes Jarbas and Canedo, Edgard},
  title   = {Authentication and Authorization in Microservices Architecture: A Systematic Literature Review},
  journal = {Applied Sciences},
  volume  = {12},
  number  = {6},
  pages   = {3023},
  year    = {2022},
  doi     = {10.3390/app12063023}
}

@article{chaurasia2026ihfd,
  author  = {Chaurasia, Bhavesh and Verma, Abhishek and Verma, Prashant},
  title   = {IHFD: An Improved Heartbeat-Based Failure Detector of Diamond-P Class for Partially Synchronous Hierarchical Distributed Systems},
  journal = {Complex \& Intelligent Systems},
  volume  = {12},
  year    = {2026},
  doi     = {10.1007/s40747-026-02423-z}
}

@article{kaushik2025qos,
  author  = {Kaushik, Nitish and Kumar, Harish and Raj, Vinay},
  title   = {A Systematic Review of QoS Enhancement Techniques in Microservices Architecture},
  journal = {Computers and Electrical Engineering},
  volume  = {125},
  year    = {2025},
  doi     = {10.1016/j.compeleceng.2025.110550}
}

@article{malyuga2021consistency,
  author  = {Малюга, К. В. and Перл, И. А. and Слапогузов, А. П.},
  title   = {Оценка применимости методов асинхронного программирования при решении проблемы согласованности данных в микросервисной среде},
  journal = {Научно-технический вестник информационных технологий, механики и оптики},
  volume  = {21},
  number  = {4},
  pages   = {473--481},
  year    = {2021},
  url     = {https://elibrary.ru/item.asp?id=46495298}
}

@article{kuznetsov2021htap,
  author  = {Кузнецов, С. Д. and Велихов, П. Е. and Фу, Ц.},
  title   = {Аналитика в реальном времени, гибридная транзакционная/аналитическая обработка, управление данными в основной памяти и энергонезависимая память},
  journal = {Труды Института системного программирования РАН},
  volume  = {33},
  number  = {3},
  pages   = {171--198},
  year    = {2021},
  url     = {https://elibrary.ru/item.asp?id=46392788}
}

@inproceedings{ivanov2021rest,
  author    = {Иванов, Г. В. and Власов, Д. В. and Околович, Л. Д. and Никифоров, И. В.},
  title     = {Проектирование REST-интерфейса системы транскодирования видеопотоков в режиме реального времени},
  booktitle = {Современные технологии в теории и практике программирования: сборник материалов научно-практической конференции},
  address   = {Санкт-Петербург},
  pages     = {209--211},
  year      = {2021},
  url       = {https://elibrary.ru/item.asp?id=45781415}
}

@article{biktashev2025scheduling,
  author  = {Бикташев, Р. А. and Никитин, Д. Д. and Семёнов, А. О.},
  title   = {Сравнительный анализ алгоритмов планирования с разделением времени для многопроцессорных систем методом имитационного моделирования на основе сетей Петри},
  journal = {XXI век: итоги прошлого и проблемы настоящего плюс},
  volume  = {14},
  number  = {4 (72)},
  pages   = {88--97},
  year    = {2025},
  url     = {https://elibrary.ru/item.asp?id=88758442}
}
"""

DOC_TITLE = "Пояснительная записка"
DOC_SUBTITLE = ("Предварительный перечень стандартов и список литературы "
                "с критериями включения и исключения для курсового проекта")


# ---------------------------------------------------------------------------
# Пояснительная записка (PDF)
# ---------------------------------------------------------------------------

def build_note_pdf(path):
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.units import cm
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
    from reportlab.lib import colors
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table,
                                    TableStyle, PageBreak, KeepTogether)

    fonts = "/System/Library/Fonts/Supplemental"
    pdfmetrics.registerFont(TTFont("TNR", os.path.join(fonts, "Times New Roman.ttf")))
    pdfmetrics.registerFont(TTFont("TNR-Bold", os.path.join(fonts, "Times New Roman Bold.ttf")))
    pdfmetrics.registerFont(TTFont("TNR-Italic", os.path.join(fonts, "Times New Roman Italic.ttf")))

    s_title = ParagraphStyle("title", fontName="TNR-Bold", fontSize=14, leading=19,
                             alignment=TA_CENTER, spaceAfter=4)
    s_h1 = ParagraphStyle("h1", fontName="TNR-Bold", fontSize=13, leading=18,
                          spaceBefore=14, spaceAfter=6)
    s_h2 = ParagraphStyle("h2", fontName="TNR-Bold", fontSize=12, leading=17,
                          spaceBefore=10, spaceAfter=4)
    s_p = ParagraphStyle("p", fontName="TNR", fontSize=12, leading=17,
                         alignment=TA_JUSTIFY, spaceAfter=6, firstLineIndent=1.25 * cm)
    s_pn = ParagraphStyle("pn", fontName="TNR", fontSize=12, leading=17,
                          alignment=TA_JUSTIFY, spaceAfter=6)
    s_li = ParagraphStyle("li", fontName="TNR", fontSize=12, leading=17,
                          alignment=TA_JUSTIFY, spaceAfter=3,
                          leftIndent=0.9 * cm, firstLineIndent=-0.35 * cm)
    s_th = ParagraphStyle("th", fontName="TNR-Bold", fontSize=10, leading=13,
                          alignment=TA_CENTER)
    s_td = ParagraphStyle("td", fontName="TNR", fontSize=10, leading=13, alignment=TA_JUSTIFY)
    s_tdc = ParagraphStyle("tdc", fontName="TNR-Bold", fontSize=10, leading=13, alignment=TA_CENTER)

    def crit_table(rows):
        header = [Paragraph(x, s_th) for x in ("ID", "Тип", "Формулировка",
                                               "Как проверяется", "Обоснование")]
        data = [header]
        widths = [1.7 * cm, 2.6 * cm, 5.2 * cm, 3.9 * cm, 3.6 * cm]
        for rid, typ, form, check, just in rows:
            data.append([Paragraph(rid, s_tdc), Paragraph(typ, s_td), Paragraph(form, s_td),
                         Paragraph(check, s_td), Paragraph(just, s_td)])
        t = Table(data, colWidths=widths, repeatRows=1)
        t.setStyle(TableStyle([
            ("GRID", (0, 0), (-1, -1), 0.6, colors.grey),
            ("BACKGROUND", (0, 0), (-1, 0), colors.Color(0.92, 0.92, 0.92)),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("LEFTPADDING", (0, 0), (-1, -1), 4),
            ("RIGHTPADDING", (0, 0), (-1, -1), 4),
            ("TOPPADDING", (0, 0), (-1, -1), 3),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
        ]))
        return t

    story = []
    # Титульный блок
    story.append(Paragraph(DOC_TITLE, s_title))
    story.append(Paragraph(DOC_SUBTITLE,
                           ParagraphStyle("subtitle", fontName="TNR", fontSize=12,
                                          leading=16, alignment=TA_CENTER, spaceAfter=2)))
    story.append(Spacer(1, 10))
    for line in (f"Студент: {STUDENT}", f"Группа: {GROUP}",
                 f"Направление подготовки: {PROGRAM}",
                 f"Тема курсового проекта: {TOPIC}",
                 f"Руководитель проекта: {SUPERVISOR}",
                 f"Дата подготовки документа: {DATE}",
                 f"Обозначение контроля: {CONTROL}"):
        story.append(Paragraph(line, s_pn))

    story.append(Paragraph("1. Описание предметной области", s_h1))
    story.append(Paragraph(
        "Курсовой проект выполняется в составе командной темы «Распределённая рендер-ферма» "
        "и посвящён личной части проекта - ядру API и модели данных. Система предназначена для "
        "рендеринга фрактальных анимаций: генерация видео разбивается на подзадачи по кадрам, "
        "распределяется между независимыми вычислительными узлами, а готовые кадры собираются "
        "в итоговый видеофайл. Ядро API является центральным компонентом фермы: оно принимает "
        "запросы на генерацию видео, хранит сведения о заданиях, подзадачах, вычислительных "
        "узлах и попытках выполнения, распределяет работу между узлами и выдаёт готовый "
        "результат.", s_p))
    story.append(Paragraph(
        "Исследуемый класс систем - распределённые системы пакетной обработки задач с "
        "централизованным оркестратором. Литература и стандарты должны покрыть следующие "
        "аспекты: распределённые транзакции и механизм компенсаций при сбоях; согласованность "
        "данных при распределённом хранении состояния заданий; оркестрация и планирование "
        "вычислительных задач; проектирование REST-интерфейсов и их стандартизация; "
        "heartbeat-модели обнаружения отказов вычислительных узлов; безопасность API; "
        "метрики качества обслуживания и мониторинга. Для итогового отчёта дополнительно "
        "используются русскоязычные источники, отбираемые по тем же критериям.", s_p))

    story.append(Paragraph("2. Критерии включения в список литературы", s_h1))
    story.append(crit_table(INC_TABLE))
    story.append(Spacer(1, 6))
    story.append(Paragraph(
        "Дополнительно к обязательным измерениям задания введён критерий INC-02: он связывает "
        "источник с личной частью проекта и отсекает работы, полезные для других подсистем "
        "фермы, но не для ядра.", s_p))

    story.append(Paragraph("3. Критерии исключения из списка литературы", s_h1))
    story.append(crit_table(EXC_TABLE))
    story.append(Spacer(1, 6))
    story.append(Paragraph(
        "Учебники и учебные пособия в список не включаются: базовые определения берутся из "
        "первоисточников и обзоров. Тезисы без полных текстов исключаются по EXC-08. "
        "Открытые отраслевые спецификации (OpenAPI, Protocol Buffers) в список литературы "
        "не попадают - они рассматриваются в перечне стандартов.", s_p))

    story.append(PageBreak())
    story.append(Paragraph("4. Краткие комментарии к спискам", s_h1))
    story.append(Paragraph(
        "Список литературы (20 источников, см. 02_Литература.csv) сгруппирован по ролям. "
        "Контекст предметной области: действующая открытая рендер-ферма Flamenco (LIT-01). "
        "Транзакции и компенсации: первоисточник модели саг (LIT-02) и три современные работы "
        "о применении и развитии саг в микросервисах (LIT-07, LIT-08, LIT-09). Согласованность "
        "распределённых данных: теорема CAP (LIT-03) и обзор проблем согласованности "
        "(LIT-10). Оркестрация вычислений: обзор модели оркестрации (LIT-11) и механизм "
        "событийной оркестрации Triggerflow (LIT-12). Инженерная практика надёжности "
        "распределённых систем: формальные методы AWS (LIT-04). Интерфейсная часть: "
        "первоисточник REST (LIT-05). Безопасность API: систематическая карта методов защиты "
        "(LIT-13) и обзор аутентификации и авторизации (LIT-14). Heartbeat-модель "
        "обнаружения отказов: современный детектор отказов (LIT-15). Мониторинг и метрики "
        "качества: систематический обзор методов QoS (LIT-16). Обзор по микросервисной "
        "архитектуре в целом (LIT-06) связывает перечисленные группы. "
        "Русскоязычный блок: согласованность данных в микросервисной среде (LIT-17), "
        "транзакционная обработка в современных СУБД (LIT-18), проектирование "
        "REST-интерфейса системы обработки видеопотоков (LIT-19), планирование задач в "
        "многопроцессорных системах (LIT-20).", s_p))
    story.append(Paragraph(
        "Перечень стандартов (8 документов, см. 03_Стандарты.csv) охватывает четыре группы. "
        "Протоколы и интерфейсы: RFC 9110 (STD-01, семантика HTTP), RFC 9457 (STD-02, формат "
        "описания ошибок API), OpenAPI 3.1.0 (STD-03, машиночитаемое описание REST API), "
        "спецификация Protocol Buffers (STD-07, контракты между подсистемами фермы). "
        "Безопасность: OWASP ASVS 5.0 (STD-04). Качество: ISO/IEC 25010:2023 (STD-05, модель "
        "качества систем). Процесс и документирование: ISO/IEC/IEEE 12207:2017 (STD-06) и "
        "ГОСТ 34.601-90 (STD-08, стадии создания автоматизированных систем). Прямые стандарты "
        "по узкой теме распределённых рендер-ферм отсутствуют, поэтому перечень составлен из "
        "смежных документов по интерфейсам, безопасности, качеству и процессам.", s_p))

    story.append(Paragraph("5. Журнал поиска", s_h1))
    story.append(Paragraph(
        "Процесс поиска документирован в 04_Журнал_поиска.csv. Поиск по англоязычным "
        "источникам выполнялся 09.12-11.12.2026 через Crossref API: двенадцать тематических "
        "поисковых запросов (этапы 1-12 журнала), сужение выдачи фильтрами по датам и "
        "типам, отбор по заголовку и аннотации, затем проверка полных описаний. Финальная "
        "верификация выполнена 15.12.2026. Каждый DOI финального списка проверен "
        "программно: запрос к Crossref возвращает корректное библиографическое описание; "
        "несуществующие DOI дают ответ 404. Известные классические работы (саги, CAP, "
        "формальные методы AWS, диссертация Р. Филдинга) включены вне периода 2021-2026 "
        "по критерию INC-03 и верифицированы отдельно.", s_p))
    story.append(Paragraph(
        "Поиск по русскоязычным источникам выполнялся 15.12.2026 вручную на eLibrary.ru: "
        "семь запросов по тем же ключевым темам, отбор по заголовку и выходным данным "
        "публикации, оценка карточек изданий. Отобраны публикации журналов из перечня ВАК "
        "(Научно-технический вестник ИТМО, Труды ИСП РАН, «XXI век: итоги прошлого и "
        "проблемы настоящего плюс») и сборника конференции по программированию; статьи "
        "изданий без устойчивой редакционной политики отклонены по EXC-01 даже при "
        "совпадении тематики. По русскоязычному этапу: отобрано 19 позиций, оценено 15, "
        "включено 4.", s_p))
    story.append(Paragraph(
        "Суммарно по всем этапам: отобрано по заголовку и аннотации 50 позиций, оценено 35, "
        "включено 20. Основные причины исключения: нерелевантность при совпадении "
        "терминологии (EXC-05) и низкое качество издания (EXC-01); также встречались дубли "
        "публикаций (EXC-03). Колонка «Найдено» в журнале содержит число записей, которое "
        "возвращает база по запросу с фильтрами; для Crossref это приблизительная оценка "
        "совпадений, поэтому отбор выполнялся по верхним страницам выдачи. Воспроизводимость "
        "обеспечивается фиксацией формулировок запросов, дат и фильтров в журнале.", s_p))

    story.append(Paragraph("6. Ограничения", s_h1))
    for li in (
        "Доступные базы и каталоги: Crossref API, arXiv, DBLP, RFC Editor, каталог "
        "OpenAPI Initiative, сайт OWASP, спецификации Protocol Buffers, реестр Росстандарта.",
        "Недоступные из автоматизированной среды базы: Scopus и Web of Science "
        "(платный доступ). Поиск в eLibrary.ru выполнен вручную 15.12.2026 (этапы 15-21 "
        "журнала поиска); русскоязычный блок включён в список.",
        "Полный текст части статей доступен только по подписке; оценка релевантности для них "
        "выполнялась по аннотациям и открытым описаниям, что отмечено в колонке "
        "«Доступность полного текста».",
        "Предпринты не включались в список литературы; программная проверка DOI через Crossref "
        "исключает ссылки на несуществующие работы.",
        "По идемпотентности русскоязычная выдача eLibrary состоит из публикаций изданий, "
        "не проходящих по критерию EXC-01; тема покрыта англоязычными источниками (LIT-02, "
        "LIT-10) и стандартом RFC 9110 (STD-01).",
        "Официальные карточки каталога ISO в ходе подготовки документа не открылись; "
        "сведения о действующих редакциях ISO/IEC 25010:2023 и ISO/IEC/IEEE 12207:2017 "
        "сверены по открытым источникам, карточки рекомендуется перепроверить вручную.",
        "Стандарты применимы частично: OWASP ASVS и ISO/IEC 25010 шире масштаба курсового "
        "проекта и используются выборочно; ГОСТ 34.601-90 применим к процессу "
        "документирования, а не к архитектуре системы.",
    ):
        story.append(Paragraph(f"• {li}", s_li))

    story.append(Paragraph("7. Состав комплекта", s_h1))
    story.append(Paragraph(
        "Комплект включает: 01_Пояснительная_записка.pdf (настоящий документ), "
        "02_Литература.csv (20 источников с полями для проверки), 03_Стандарты.csv "
        "(8 нормативных и технических документов), 04_Журнал_поиска.csv (21 этап отбора) "
        "и 05_Ссылки.bib (библиографическая выгрузка). Идентификаторы LIT-xx и STD-xx "
        "согласованы между настоящим документом и таблицами.", s_p))

    story.append(Paragraph("8. Использование инструментов искусственного интеллекта", s_h1))
    s_q = ParagraphStyle("q", fontName="TNR-Bold", fontSize=12, leading=17,
                         alignment=TA_JUSTIFY, spaceBefore=4, spaceAfter=2)
    story.append(Paragraph("Какая модель использовалась?", s_q))
    story.append(Paragraph(
        "При подготовке работы использовалась языковая модель GLM-5.3-Flash.", s_p))
    story.append(Paragraph("Для чего применялась модель?", s_q))
    story.append(Paragraph(
        "Во-первых, для автоматизированного поиска и первичного отсева источников: модель "
        "выполняла поисковые запросы к базам научных публикаций (Crossref), программную "
        "проверку DOI и составление чернового журнала поиска по фактически выполненным "
        "запросам. Отбор изданий по критериям включения и исключения, решение о включении "
        "каждого источника в список и проверка библиографических описаний выполнены "
        "автором.", s_p))
    story.append(Paragraph(
        "Во-вторых, для редакторской правки текста: проверка орфографии и грамматики, "
        "исправление структуры предложений, устранение разговорных формулировок и "
        "жаргонизмов, приведение текста к научно-техническому стилю. Содержание записки - "
        "формулировки критериев, состав перечня стандартов, описание предметной области и "
        "выводы - подготовлено автором; результаты работы модели использовались как "
        "черновые и были проверены автором.", s_p))

    def on_page(canvas, doc_):
        canvas.saveState()
        canvas.setFont("TNR", 11)
        canvas.drawCentredString(A4[0] / 2, 1.1 * cm, str(canvas.getPageNumber()))
        canvas.restoreState()

    doc = SimpleDocTemplate(path, pagesize=A4,
                            leftMargin=2.5 * cm, rightMargin=2 * cm,
                            topMargin=2 * cm, bottomMargin=2 * cm,
                            title=DOC_TITLE, author=STUDENT)
    doc.build(story, onFirstPage=on_page, onLaterPages=on_page)


# ---------------------------------------------------------------------------
# CSV и BibTeX
# ---------------------------------------------------------------------------

def write_csv(path, header, rows):
    with open(path, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f, delimiter=";", lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


def main():
    os.makedirs(OUT_DIR, exist_ok=True)

    pdf_path = os.path.join(OUT_DIR, "01_Пояснительная_записка.pdf")
    build_note_pdf(pdf_path)
    print("pdf: ", pdf_path)

    lit_rows = [[l["id"], l["typ"], l["authors"], l["title"], l["source"], l["year"],
                 l["lang"], l["base"], l["doi"], l["access"], l["relev"], l["inc"],
                 l["exc"], l["topic"], l["note"]] for l in LIT]
    lit_path = os.path.join(OUT_DIR, "02_Литература.csv")
    write_csv(lit_path, CSV_HEADER_LIT, lit_rows)
    print("csv: ", lit_path)

    std_rows = [[s["id"], s["den"], s["name"], s["year"], s["status"], s["org"],
                 s["area"], s["appl"], s["src"], s["limits"], s["comment"]] for s in STD]
    std_path = os.path.join(OUT_DIR, "03_Стандарты.csv")
    write_csv(std_path, CSV_HEADER_STD, std_rows)
    print("csv: ", std_path)

    jrn_path = os.path.join(OUT_DIR, "04_Журнал_поиска.csv")
    write_csv(jrn_path, CSV_HEADER_JOURNAL, JOURNAL)
    print("csv: ", jrn_path)

    bib_path = os.path.join(OUT_DIR, "05_Ссылки.bib")
    with open(bib_path, "w", encoding="utf-8") as f:
        f.write(BIBTEX)
    print("bib: ", bib_path)

    zip_path = os.path.join(BASE, "docs", "LiteratureStandardsNote",
                            "Лысин_Кирилл_Сергеевич_МБРАПС261_КТ1_2.zip")
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
        for fn in ("01_Пояснительная_записка.pdf", "02_Литература.csv",
                   "03_Стандарты.csv", "04_Журнал_поиска.csv", "05_Ссылки.bib"):
            z.write(os.path.join(OUT_DIR, fn), fn)
    print("zip: ", zip_path)

    # Контрольные числа
    recent = sum(1 for l in LIT if int(l["year"]) >= 2021)
    surveys = sum(1 for l in LIT if "обзор" in str(l["typ"]) or "диссертация" in str(l["typ"]))
    print(f"источников: {len(LIT)} (2021-2026: {recent}; обзоры/диссертации: {surveys}); "
          f"стандартов: {len(STD)}; этапов журнала: {len(JOURNAL)}")


if __name__ == "__main__":
    main()
