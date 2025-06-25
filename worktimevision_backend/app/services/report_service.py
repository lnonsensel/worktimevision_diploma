from fpdf import FPDF
from app.utils.logger import setup_logger
from app.services.inference_service import get_inference
from app.services.rps.config import fonts, images, SAVEPATH
from app.db import crud
from app.db.database import get_db
from app.schemas.schemas import ReportCreate
from app.services.rps.mermaids import render_mermaid_to_image
from datetime import datetime
import tempfile
import os

logger = setup_logger("report_service")

class PDFReport(FPDF):
    def header(self):
        self.add_font('gostrus', '', fonts['GOSTRUS.ttf'], uni=True)
        self.set_font('gostrus', '', 14)
        self.cell(0, 10, "WorkTimeVision - Отчёт",0, 0, "C")
        self.image(images["favicon.png"], x=self.get_x() // 2, y=self.get_y() // 2, w=5, h=5)
        self.ln(10)
    
    def footer(self):
        self.set_y(-15)
        self.set_font('gostrus', '', 14)
        self.cell(0, 10, f"{self.page_no()}", 0, 0, "C")


def generate_gantt_mermaid(employee_activities):
    # Формируем mermaid-код для диаграммы Гантта по активностям
    mermaid = ["gantt", "    title Активности сотрудников"]
    mermaid.append("    dateFormat  YYYY-MM-DDTHH:mm:ss")
    for emp in employee_activities:
        name = emp["name"]
        mermaid.append(f"    section {name}")
        for act in emp["activities"]:
            start = act.start_time.strftime('%Y-%m-%dT%H:%M:%S')
            end = act.end_time.strftime('%Y-%m-%dT%H:%M:%S')
            label = f"Label {act.label}"
            mermaid.append(f"    {label} :done, {start}, {end}")
    return '\n'.join(mermaid)


def calculate_metrics(employees: list[dict]):
    """Добавляет дополнительные метрики в словари сотрудников."""
    for emp in employees:
        productive = emp.get("productive_time", 0)
        total = emp.get("total_time", 0)
        activities = emp.get("activities", [])

        emp["idle_time"] = max(total - productive, 0)
        emp["num_activities"] = len(activities)
        if activities:
            durations = [
                (act.end_time - act.start_time).total_seconds() / 60.0
                for act in activities
            ]
            emp["avg_activity"] = sum(durations) / len(durations)
        else:
            emp["avg_activity"] = 0.0

def generate_pdf_report(
    report_data: dict,
    name: str,
    period_start,
    period_end,
    download_url: str,
    output_path: str,
) -> str:
    inference = get_inference()
    inference.save_activities()
    db = next(get_db())
    # Сохраняем отчет в БД
    report_obj = ReportCreate(
        name=name,
        period_start=period_start,
        period_end=period_end,
        report_type='pdf',
        generated_by=None
    )
    db_report = crud.create_report(db, report_obj)
    # После создания отчёта обновляем ссылку на скачивание
    db_report.download_url = download_url
    db.commit()
    db.refresh(db_report)
    employees = report_data["employees"]
    period = report_data["period"]
    logger.info(f"Generating PDF report, {employees}")

    # Рассчитываем дополнительные метрики для сотрудников
    calculate_metrics(employees)
    
    pdf = PDFReport()
    pdf.add_page()
    pdf.set_font('gostrus', '', 14)
    pdf.cell(0, 10, f"Отчет за период: {period}", 0, 1)
    pdf.ln(10)
    total_prod = sum(e.get("productive_time", 0) for e in employees)
    total_time = sum(e.get("total_time", 0) for e in employees)
    overall_kpi = total_prod / total_time if total_time else 0
    pdf.set_font('gostrus', '', 12)
    pdf.cell(0, 10, f"Средний KPI по всем сотрудникам: {overall_kpi:.2f}", 0, 1)
    pdf.ln(5)
    
    pdf.set_font('gostrus', '', 14)
    pdf.cell(0, 10, "Эффективность сотрудников:", 0, 1)
    pdf.set_font('gostrus', '', 10)
    
    headers = [
        "Сотрудник",
        "Продуктивное время",
        "Общее время",
        "Простой",
        "KPI",
        "Кол-во активностей",
        "Средняя активность (мин)",
    ]
    col_widths = [45, 30, 30, 25, 20, 30, 40]
    
    for i, header in enumerate(headers):
        pdf.cell(col_widths[i], 10, header, 1)
    pdf.ln()
    for employee in employees:
        prod = employee.get("productive_time", 0)
        total = employee.get("total_time", 0)
        idle = employee.get("idle_time", 0)
        kpi = employee.get("kpi", 0)
        count = employee.get("num_activities", 0)
        avg = employee.get("avg_activity", 0)

        pdf.cell(col_widths[0], 10, employee["name"], 1)
        pdf.cell(col_widths[1], 10, f"{prod:.2f} ч", 1)
        pdf.cell(col_widths[2], 10, f"{total:.2f} ч", 1)
        pdf.cell(col_widths[3], 10, f"{idle:.2f} ч", 1)
        pdf.cell(col_widths[4], 10, f"{kpi:.2f}", 1)
        pdf.cell(col_widths[5], 10, str(count), 1)
        pdf.cell(col_widths[6], 10, f"{avg:.1f}", 1)
        pdf.ln()
    pdf.ln(10)
    # Генерация и вставка диаграммы Гантта
    try:
        mermaid_code = generate_gantt_mermaid(employees)
        with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as tmp:
            gantt_path = tmp.name
        render_mermaid_to_image(mermaid_code, gantt_path)
        pdf.image(gantt_path, x=10, w=180)
    except Exception as e:
        logger.error(f"Ошибка генерации диаграммы Гантта: {e}")
    finally:
        if 'gantt_path' in locals() and os.path.exists(gantt_path):
            os.remove(gantt_path)

    pdf.output(output_path)
    return output_path



def get_random_name():
    from random import choice
    path = os.path.join(os.path.dirname(__file__), '..', 'names.txt')
    with open(path) as file:
        names = file.read().strip().split('\n')
    return choice(names)

def generate_example_pdf():
    from random import randint
    from time import time
    from datetime import datetime
    employee_gen = lambda prod, total: {'name': get_random_name(), 'productive_time': prod, 'total_time': total, 'kpi': round(100 * (prod/total), 1)}
    employees = []
    total = randint(1000, 10000)
    for employee_id in range(10):
        prod = randint(100, total)
        employees.append(employee_gen(prod, total))
    period_left = int(time())
    period_right = period_left + total
    period_left = str(datetime.fromtimestamp(period_left).strftime("%H:%M:%S %d-%m-%Y"))
    period_right = str(datetime.fromtimestamp(period_right).strftime("%H:%M:%S %d-%m-%Y"))
    period = f'{period_left} <-> {period_right}'
    data = {"period": period, "employees": employees}
    output = os.path.join(SAVEPATH, "example.pdf")
    generate_pdf_report(
        data,
        "example.pdf",
        datetime.now(),
        datetime.now(),
        "/download/example.pdf",
        output,
    )
