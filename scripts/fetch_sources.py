#!/usr/bin/env python3
"""Сбор и разбор русскоязычных источников для КТ_1_2.

Команды:
  search   - автоматический поиск в КиберЛенинке по запросам (GET, без браузера);
             если площадка блокирует - просто сообщит об этом
  parse    - разбор сохранённых в sources_raw/ HTML-страниц (КиберЛенинка
             и/или eLibrary) в выжимку candidates.md для отбора источников

Запуск: .venv/bin/python scripts/fetch_sources.py search
        .venv/bin/python scripts/fetch_sources.py parse
"""
import html
import os
import re
import sys
import time
import urllib.parse
import urllib.request

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(BASE, "docs", "LiteratureStandardsNote", "sources_raw")
UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/126.0 Safari/537.36")

QUERIES = [
    ("q1", "распределённые системы оркестрация задач"),
    ("q2", "микросервисы согласованность данных транзакции"),
    ("q3", "идемпотентность распределённые системы"),
    ("q4", "распределённая обработка данных планирование задач"),
    ("q5", "REST API проектирование веб-сервисов"),
    ("q6", "рендеринг распределённый вычислительный кластер"),
    ("q7", "транзакционная обработка данных СУБД"),
]


def fetch(url, timeout=20):
    req = urllib.request.Request(url, headers={"User-Agent": UA,
                                               "Accept-Language": "ru,en;q=0.8"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode("utf-8", "replace")


def save(name, content):
    os.makedirs(RAW, exist_ok=True)
    path = os.path.join(RAW, name)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    return path


# ---------------------------------------------------------------------------
# search: КиберЛенинка
# ---------------------------------------------------------------------------

def cmd_search():
    print("Поиск в КиберЛенинке (GET)...\n")
    for qid, q in QUERIES:
        url = ("https://cyberleninka.ru/search?q="
               + urllib.parse.quote(q))
        try:
            page = fetch(url)
        except Exception as e:
            print(f"[{qid}] {q}\n  ОШИБКА: {e}")
            print("  КиберЛенинка недоступна без браузера - этот запрос ищите")
            print("  вручную (см. docs/LiteratureStandardsNote/ELIBRARY_QUERIES.md),\n")
            continue
        save(f"{qid}_cl_results.html", page)
        links = []
        for m in re.finditer(r'href="(/article/[^"#]+)"[^>]*>(.*?)</a>', page, re.S):
            href = html.unescape(m.group(1))
            title = re.sub(r"<[^>]+>", "", m.group(2)).strip()
            if href not in [h for h, _ in links] and title:
                links.append((href, title))
        print(f"[{qid}] {q} -> найдено {len(links)} статей:")
        for href, title in links[:10]:
            print(f"    {title[:90]}")
        if not links:
            print("    (страница сохранена, но статей не распознано - возможна "
                  "заглушка; проверьте файл вручную)")
        # карточки первых статей
        for i, (href, title) in enumerate(links[:5], 1):
            try:
                card = fetch("https://cyberleninka.ru" + href)
                slug = re.sub(r"\W+", "_", href.split("/")[-1])[:40]
                save(f"{qid}_cl_lit{i}_{slug}.html", card)
                time.sleep(1.5)
            except Exception as e:
                print(f"    карточка {i}: не скачалась ({e})")
        print()
    print("Готово. Дальше: .venv/bin/python scripts/fetch_sources.py parse")


# ---------------------------------------------------------------------------
# parse: разбор любых сохранённых страниц
# ---------------------------------------------------------------------------

def meta_value(page, key):
    m = re.search(r'<meta[^>]+(?:name|property)=["\']' + re.escape(key)
                  + r'["\'][^>]+content=["\']([^"\']*)["\']', page, re.I)
    if not m:
        m = re.search(r'<meta[^>]+content=["\']([^"\']*)["\'][^>]+(?:name|property)=["\']'
                      + re.escape(key) + r'["\']', page, re.I)
    return html.unescape(m.group(1)).strip() if m else ""


def strip_tags(fragment):
    return re.sub(r"\s+", " ", html.unescape(
        re.sub(r"<[^>]+>", " ", fragment))).strip()


def parse_cyberleninka(page):
    out = {}
    out["Название"] = (meta_value(page, "citation_title")
                       or meta_value(page, "og:title")).strip(" | КиберЛенинка")
    authors = re.findall(r'name="citation_author" content="([^"]+)"', page)
    if authors:
        out["Авторы"] = "; ".join(html.unescape(a) for a in authors[:6])
    out["Журнал"] = meta_value(page, "citation_journal_title")
    out["Год"] = meta_value(page, "citation_publication_date")[:4] \
        or meta_value(page, "citation_online_date")[:4]
    out["DOI"] = meta_value(page, "citation_doi")
    out["URL"] = meta_value(page, "og:url") or meta_value(page, "citation_fulltext_url")
    return out


def parse_elibrary(page):
    out = {}
    m = re.search(r"<title>(.*?)</title>", page, re.S)
    if m:
        out["Заголовок страницы"] = strip_tags(m.group(1))[:160]
    # карточка публикации: поля выходных данных встречаются текстом
    for key, pat in [("Авторы", r'"M-sohip"[^>]*>(.*?)</a>'),
                     ("Журнал", r'Наименование издания.*?<td[^>]*>(.*?)</td>'),
                     ("Год", r"Год публикации.*?<td[^>]*>(.*?)</td>")]:
        mm = re.search(pat, page, re.S | re.I)
        if mm:
            out[key] = strip_tags(mm.group(1))[:200]
    ids = re.findall(r'item\.asp\?id=(\d+)', page)
    if ids:
        out["ID eLibrary"] = ", ".join(sorted(set(ids))[:10])
    return out


def cmd_parse():
    if not os.path.isdir(RAW):
        print("Каталог sources_raw/ пуст - сначала сохраните страницы или "
              "запустите search.")
        return
    report = ["# Кандидаты в русскоязычный блок литературы (авторазбор)\n"]
    n_files = 0
    for fn in sorted(os.listdir(RAW)):
        if not fn.lower().endswith((".html", ".htm")):
            continue
        path = os.path.join(RAW, fn)
        page = open(path, encoding="utf-8", errors="replace").read()
        n_files += 1
        report.append(f"\n## {fn}\n")
        if "cyberleninka" in page.lower() or "citation_title" in page:
            data = parse_cyberleninka(page)
            report.append("Тип: КиберЛенинка (карточка статьи)")
        elif "elibrary" in page.lower() or "item.asp" in page:
            data = parse_elibrary(page)
            report.append("Тип: eLibrary")
        else:
            data = {"Заголовок страницы":
                    (re.search(r"<title>(.*?)</title>", page, re.S) or [None, "?"])
                    and strip_tags(re.search(r"<title>(.*?)</title>", page, re.S).group(1))[:120]}
        for k, v in data.items():
            if v:
                report.append(f"- {k}: {v}")
        text = strip_tags(page)
        report.append(f"- Фрагмент текста: {text[:600]}")
    out_path = os.path.join(RAW, "candidates.md")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(report))
    print(f"Разобрано файлов: {n_files}")
    print(f"Выжимка: {out_path}")
    print("Пришлите этот файл агенту (или просто скажите - он прочитает сам).")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "search":
        cmd_search()
    elif cmd == "parse":
        cmd_parse()
    else:
        print(__doc__)
