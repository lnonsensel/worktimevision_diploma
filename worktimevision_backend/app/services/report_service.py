import pandas as pd
from fpdf import FPDF
import base64
from app.utils.logger import setup_logger
from app.services.inference_service import get_inference
from app.services.rps.config import fonts, images, SAVEPATH
from app.db.crud import get_report_data
from app.db.database import get_db
import mermaid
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


def generate_pdf_report(report_data: dict) -> bytes:
    inference = get_inference()
    inference.save_activities()
    db = next(get_db())

    employees = report_data['employees']
    period = report_data['period']
    logger.info(f"Generating PDF report, {employees['activities']}")
    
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
        pdf.cell(col_widths[0], 10, employee["name"], 1)
        pdf.cell(col_widths[1], 10, f"{employee.get('productive_time', 0):.2f} ч", 1)
        pdf.cell(col_widths[2], 10, f"{employee.get('total_time', 0):.2f} ч", 1)
        pdf.cell(col_widths[3], 10, f"{employee.get('kpi', 0):.2f}", 1)
        pdf.ln()
    
    pdf.ln(20)
    pdf.cell(0, 10, "График эффективности по отделам:", 0, 1)
    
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