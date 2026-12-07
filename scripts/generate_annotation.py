#!/usr/bin/env python3
"""Генерация документа «Аннотация, цель и задачи курсового проекта» (.docx и .pdf).

Использование: .venv/bin/python scripts/generate_annotation.py
"""
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(BASE, "docs", "Annotation")

DOC_TITLE = "Аннотация, цель и задачи курсового проекта"
TOPIC = "Распределённая рендер-ферма. Ядро API и модель данных"
STUDENT = "Лысин Кирилл Сергеевич"
GROUP = "МБРАПС261"
PROGRAM = "Бэкенд-разработка и архитектура программных систем"
SUPERVISOR = "Хомутов Владимир Николаевич"
DATE = "06.12.2026"

ANNOTATION = [
    "Рендеринг фрактальной анимации высокого качества требует вычисления сотен кадров; на "
    "одном сервере такой расчёт занимает недопустимо продолжительное время, поэтому обработка "
    "кадров распределяется между независимыми вычислительными узлами распределённой фермы. "
    "Центральным компонентом системы является ядро API: оно принимает запросы на генерацию "
    "видео, хранит сведения о задачах, подзадачах и вычислительных узлах, распределяет работы "
    "между узлами и объединяет выполненные кадры в готовый результат. Актуальность проекта "
    "обусловлена тем, что работоспособность распределённой фермы в целом определяется "
    "архитектурой ядра и моделью данных, а проектирование центрального компонента "
    "распределённой системы является типовой инженерной задачей, возникающей при построении "
    "облачных платформ и систем пакетной обработки данных.",

    "Целью работы является разработка ядра API и модели данных распределённой рендер-фермы, "
    "обеспечивающих постановку задач рендеринга, контроль их выполнения и выдачу готового "
    "результата.",

    "Объект исследования - распределённая система рендеринга видеоизображений. Предмет "
    "проектирования - архитектура ядра API и модель данных фермы: структура хранения задач, "
    "подзадач, вычислительных узлов и попыток выполнения, REST-контракты постановки и "
    "мониторинга задач, механизмы атомарного создания задач и агрегации состояния.",

    "Проектирование и реализация выполняются на языке Python с использованием "
    "веб-фреймворка FastAPI и реляционной СУБД PostgreSQL; взаимодействие с остальными "
    "подсистемами фермы - через контракты Protocol Buffers. Применяются методы реляционного "
    "проектирования баз данных, транзакционной обработки данных и автоматизированного "
    "тестирования, включая интеграционные тесты с базой данных и проверку конкурентного "
    "доступа.",

    "Ожидаемые результаты: ядро системы с реализованными REST-эндпоинтами постановки, "
    "мониторинга и скачивания результата, схема базы данных с миграциями, спецификация "
    "OpenAPI, комплект автоматизированных тестов и техническая документация.",
]

GOAL = ("Разработать ядро API и модель данных распределённой рендер-фермы, обеспечивающие "
        "постановку, мониторинг и выдачу результата задач рендеринга.")

TASKS = [
    "Проанализировать предметную область и программные аналоги распределённых систем "
    "обработки задач; сформулировать требования к ядру API и модели данных фермы.",
    "Спроектировать модель данных и REST-контракты ядра; зафиксировать контракты "
    "взаимодействия с другими подсистемами фермы.",
    "Реализовать REST API постановки и мониторинга задач с валидацией входных данных "
    "и атомарным созданием задач и подзадач.",
    "Реализовать сборку статуса выполнения из состояния подзадач и отдачу готового "
    "видеофайла.",
    "Провести модульное и интеграционное тестирование ядра, включая сценарии "
    "конкурентного доступа к данным.",
    "Подготовить техническую документацию с описанием модели данных, API и инструкцией "
    "по запуску системы.",
]

KEYWORDS_RU = ("распределённые системы, оркестрация задач, REST, PostgreSQL, FastAPI, "
               "транзакционная обработка данных, автоматизированное тестирование")
KEYWORDS_EN = ("distributed systems, task orchestration, REST, PostgreSQL, FastAPI, "
               "transactional data processing, automated testing")


def info_lines():
    return [
        f"Студент: {STUDENT}",
        f"Группа: {GROUP}",
        f"Направление подготовки: {PROGRAM}",
        f"Тема курсового проекта: {TOPIC}",
        f"Руководитель проекта: {SUPERVISOR}",
        f"Дата подготовки документа: {DATE}",
    ]


# ---------------------------------------------------------------------------
# .docx
# ---------------------------------------------------------------------------

def generate_docx():
    from docx import Document
    from docx.shared import Pt, Cm
    from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
    from docx.oxml.ns import qn
    from docx.oxml import OxmlElement

    doc = Document()
    style = doc.styles["Normal"]
    style.font.name = "Times New Roman"
    style.font.size = Pt(12)
    for sec in doc.sections:
        sec.top_margin = Cm(2)
        sec.bottom_margin = Cm(2)
        sec.left_margin = Cm(2.5)
        sec.right_margin = Cm(2)

    def para(text, bold=False, center=False, size=None, space_after=6, first_indent=None):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER if center else WD_ALIGN_PARAGRAPH.JUSTIFY
        fmt = p.paragraph_format
        fmt.space_after = Pt(space_after)
        fmt.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
        if first_indent is not None:
            fmt.first_line_indent = Cm(first_indent)
        r = p.add_run(text)
        r.bold = bold
        if size:
            r.font.size = Pt(size)
        return p

    # заголовок и сведения
    para(DOC_TITLE, bold=True, center=True, size=14, space_after=2)
    para(TOPIC, bold=True, center=True, size=13, space_after=10)
    for line in info_lines():
        para(line, space_after=2)

    para("Аннотация", bold=True, space_after=6)
    for block in ANNOTATION:
        para(block, first_indent=1.25)

    para("Цель курсового проекта", bold=True, space_after=6)
    para(GOAL, first_indent=1.25)

    para("Задачи курсового проекта", bold=True, space_after=6)
    for i, task in enumerate(TASKS, 1):
        para(f"{i}. {task}", space_after=4)

    para("Ключевые слова", bold=True, space_after=6)
    para(KEYWORDS_RU, first_indent=1.25, space_after=4)
    para(KEYWORDS_EN, first_indent=1.25, space_after=4)

    # нумерация страниц (нижний колонтитул, по центру)
    footer = doc.sections[0].footer
    fp = footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = fp.add_run()
    fld1 = OxmlElement("w:fldChar"); fld1.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText"); instr.set(qn("xml:space"), "preserve"); instr.text = "PAGE"
    fld2 = OxmlElement("w:fldChar"); fld2.set(qn("w:fldCharType"), "end")
    run._r.append(fld1); run._r.append(instr); run._r.append(fld2)

    path = os.path.join(OUT_DIR, "Лысин_Кирилл_Сергеевич_МБРАПС261_Курсовая_Аннотация.docx")
    doc.save(path)
    return path


# ---------------------------------------------------------------------------
# .pdf
# ---------------------------------------------------------------------------

def generate_pdf():
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.units import cm
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer)

    fonts = "/System/Library/Fonts/Supplemental"
    pdfmetrics.registerFont(TTFont("TNR", os.path.join(fonts, "Times New Roman.ttf")))
    pdfmetrics.registerFont(TTFont("TNR-Bold", os.path.join(fonts, "Times New Roman Bold.ttf")))

    s_title = ParagraphStyle("title", fontName="TNR-Bold", fontSize=14, leading=19,
                             alignment=TA_CENTER, spaceAfter=2)
    s_topic = ParagraphStyle("topic", fontName="TNR-Bold", fontSize=13, leading=18,
                             alignment=TA_CENTER, spaceAfter=10)
    s_info = ParagraphStyle("info", fontName="TNR", fontSize=12, leading=17,
                            alignment=TA_JUSTIFY, spaceAfter=2)
    s_h = ParagraphStyle("h", fontName="TNR-Bold", fontSize=12, leading=17,
                         spaceBefore=12, spaceAfter=6)
    s_p = ParagraphStyle("p", fontName="TNR", fontSize=12, leading=17,
                         alignment=TA_JUSTIFY, spaceAfter=6, firstLineIndent=1.25 * cm)
    s_task = ParagraphStyle("task", fontName="TNR", fontSize=12, leading=17,
                            alignment=TA_JUSTIFY, spaceAfter=4)

    story = [Paragraph(DOC_TITLE, s_title), Paragraph(TOPIC, s_topic), Spacer(1, 6)]
    for line in info_lines():
        story.append(Paragraph(line, s_info))
    story.append(Paragraph("Аннотация", s_h))
    for block in ANNOTATION:
        story.append(Paragraph(block, s_p))
    story.append(Paragraph("Цель курсового проекта", s_h))
    story.append(Paragraph(GOAL, s_p))
    story.append(Paragraph("Задачи курсового проекта", s_h))
    for i, task in enumerate(TASKS, 1):
        story.append(Paragraph(f"{i}. {task}", s_task))
    story.append(Paragraph("Ключевые слова", s_h))
    story.append(Paragraph(KEYWORDS_RU, s_p))
    story.append(Paragraph(KEYWORDS_EN, s_p))

    def on_page(canvas, doc_):
        canvas.saveState()
        canvas.setFont("TNR", 11)
        canvas.drawCentredString(A4[0] / 2, 1.1 * cm, str(canvas.getPageNumber()))
        canvas.restoreState()

    path = os.path.join(OUT_DIR, "Лысин_Кирилл_Сергеевич_МБРАПС261_Курсовая_Аннотация.pdf")
    doc = SimpleDocTemplate(path, pagesize=A4,
                            leftMargin=2.5 * cm, rightMargin=2 * cm,
                            topMargin=2 * cm, bottomMargin=2 * cm,
                            title=DOC_TITLE, author=STUDENT)
    doc.build(story, onFirstPage=on_page, onLaterPages=on_page)
    return path


if __name__ == "__main__":
    os.makedirs(OUT_DIR, exist_ok=True)
    print("docx:", generate_docx())
    print("pdf: ", generate_pdf())
    words = sum(len(b.split()) for b in ANNOTATION)
    print(f"объём аннотации: {words} слов (требование: 150-300)")
