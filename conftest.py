from datetime import datetime

import pytest
from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

results = []


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call":
        results.append({
            "name": item.name,
            "status": "PASSED" if report.passed else "FAILED",
            "time": f"{report.duration:.3f} c",
        })


def _shade(cell, color):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:fill"), color)
    tc_pr.append(shd)


def pytest_sessionfinish(session, exitstatus):
    if not results:
        return

    doc = Document()
    doc.add_heading("Результаты тестирования API", level=1)
    doc.add_paragraph(f"Дата запуска: {datetime.now():%d.%m.%Y %H:%M}")

    passed = sum(r["status"] == "PASSED" for r in results)
    doc.add_paragraph(f"Всего тестов: {len(results)}. Успешно: {passed}. "
                      f"Провалено: {len(results) - passed}.")

    table = doc.add_table(rows=1, cols=4)
    table.style = "Table Grid"
    for cell, title in zip(table.rows[0].cells, ["№", "Тест", "Результат", "Время"]):
        cell.text = title
        cell.paragraphs[0].runs[0].bold = True
        _shade(cell, "D9E2F3")

    for i, r in enumerate(results, 1):
        row = table.add_row().cells
        row[0].text = str(i)
        row[1].text = r["name"]
        row[2].text = r["status"]
        row[3].text = r["time"]
        _shade(row[2], "C6EFCE" if r["status"] == "PASSED" else "FFC7CE")
        row[2].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER

    doc.save("test_results.docx")
    print("\n[conftest] Результаты сохранены в test_results.docx")