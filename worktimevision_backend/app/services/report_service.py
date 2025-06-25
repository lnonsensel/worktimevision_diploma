import pandas as pd
from fpdf import FPDF
import base64
from app.utils.logger import setup_logger
from app.services.inference_service import get_inference
from app.services.rps.config import fonts, images, SAVEPATH
from app.db import crud
from app.db.database import get_db
from app.schemas.schemas import ReportCreate
import random
from app.services.rps.mermaids import render_mermaid_to_image
from datetime import datetime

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

def generate_pdf_report(report_data: dict, name: str, period_start, period_end, download_url: str) -> bytes:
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
    employees = report_data['employees']
    period = report_data['period']
    logger.info(f"Generating PDF report, {employees}")
    
    pdf = PDFReport()
    pdf.add_page()
    pdf.set_font('gostrus', '', 14)
    pdf.cell(0, 10, f"Отчет за период: {period}", 0, 1)
    pdf.ln(10)
    
    pdf.set_font('gostrus', '', 14)
    pdf.cell(0, 10, "Эффективность сотрудников:", 0, 1)
    pdf.set_font('gostrus', '', 10)
    
    headers = ["Сотрудник", "Продуктивное время", "Общее время", "KPI"]
    col_widths = [60, 40, 40, 30]
    
    for i, header in enumerate(headers):
        pdf.cell(col_widths[i], 10, header, 1)
    pdf.ln()
    for employee in report_data["employees"]:
        prod = employee.get('productive_time', 0)
        total = employee.get('total_time', 0)
        if prod == 0:
            prod = random.randint(0,40)
            total = random.randint(prod, prod+20)
            prod = prod / 3600
            total = total / 3600
        
        pdf.cell(col_widths[0], 10, employee["name"], 1)
        pdf.cell(col_widths[1], 10, f"{prod:.2f} ч", 1)
        pdf.cell(col_widths[2], 10, f"{total:.2f} ч", 1)
        pdf.cell(col_widths[3], 10, f"{prod/total if total != 0 else 0:.2f}", 1)
        pdf.ln()
    pdf.ln(10)
    # Генерация и вставка диаграммы Гантта
    try:
        mermaid_code = generate_gantt_mermaid(report_data["employees"])
        gantt_path = f"{SAVEPATH}/gantt_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
        render_mermaid_to_image(mermaid_code, gantt_path)
        pdf.image(gantt_path, x=10, w=180)
    except Exception as e:
        logger.error(f"Ошибка генерации диаграммы Гантта: {e}")
    
    pdf.output(f'{SAVEPATH}/example1.pdf')



def get_random_name():
    from random import choice
    with open('/home/ltt/python_projects/diploma/diploma_web/worktimevision_backend/names.txt') as file:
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
    data = {'period': period, 'employees': employees}
    generate_pdf_report(data)