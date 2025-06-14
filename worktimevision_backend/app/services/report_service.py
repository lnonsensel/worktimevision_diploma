# app/services/report_service.py
import pandas as pd
from fpdf import FPDF
import base64
from app.utils.logger import setup_logger

logger = setup_logger("report_service")

class PDFReport(FPDF):
    def header(self):
        self.set_font("Arial", "B", 12)
        self.cell(0, 10, "WorkTimeVision - Анализ эффективности", 0, 1, "C")
        self.ln(10)
    
    def footer(self):
        self.set_y(-15)
        self.set_font("Arial", "I", 8)
        self.cell(0, 10, f"Страница {self.page_no()}", 0, 0, "C")

def generate_pdf_report(report_data: dict) -> bytes:
    """Генерация PDF отчета на основе данных"""
    logger.info("Generating PDF report")
    
    pdf = PDFReport()
    pdf.add_page()
    pdf.set_font("Arial", size=12)
    
    # Заголовок
    pdf.cell(0, 10, f"Отчет за период: {report_data['period']}", 0, 1)
    pdf.ln(10)
    
    # Таблица с данными по сотрудникам
    pdf.set_font("Arial", "B", 12)
    pdf.cell(0, 10, "Эффективность сотрудников:", 0, 1)
    pdf.set_font("Arial", size=10)
    
    headers = ["Сотрудник", "Продуктивное время", "Общее время", "KPI"]
    col_widths = [60, 40, 40, 30]
    
    # Заголовки таблицы
    for i, header in enumerate(headers):
        pdf.cell(col_widths[i], 10, header, 1)
    pdf.ln()
    
    # Данные сотрудников
    for employee in report_data["employees"]:
        pdf.cell(col_widths[0], 10, employee["name"], 1)
        pdf.cell(col_widths[1], 10, f"{employee.get('productive_time', 0):.2f} ч", 1)
        pdf.cell(col_widths[2], 10, f"{employee.get('total_time', 0):.2f} ч", 1)
        pdf.cell(col_widths[3], 10, f"{employee.get('kpi', 0):.2f}", 1)
        pdf.ln()
    
    # График (заглушка)
    pdf.ln(20)
    pdf.cell(0, 10, "График эффективности по отделам:", 0, 1)
    
    # В реальной системе здесь будет вставка графика
    # pdf.image("temp_chart.png", x=10, y=pdf.get_y(), w=180)
    
    # Сохраняем PDF в бай