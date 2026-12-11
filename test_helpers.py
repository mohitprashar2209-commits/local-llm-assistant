"""
Generate the full 19-page Project Report matching the uploaded PDF scheme.
Names:
- Mohit Prashar (12524218)
- Lokesh Datta (12522332)
- Hassil (12522691)
Mentor: Priyanshi Saxena
Group: AI Foundations, Group 8
Course: B.Tech CSE AIML
"""

import os
from fpdf import FPDF

class ProjectReportPDF(FPDF):
    def __init__(self):
        super().__init__(orientation='P', unit='mm', format='A4')
        self.set_auto_page_break(auto=False)
        self.set_margins(left=20, top=20, right=20)
        
    def footer(self):
        # Footer on pages 4 to 19
        if self.page_no() >= 4:
            self.set_y(-18)
            # Thin divider line
            self.set_draw_color(200, 200, 200)
            self.set_line_width(0.3)
            self.line(20, 280, 190, 280)
            
            self.set_font('helvetica', '', 8)
            self.set_text_color(100, 100, 100)
            self.set_y(-15)
            self.cell(120, 6, 'Domain-Specific Local LLM Assistant with Guardrails & Offline Deployment', align='L')
            self.cell(50, 6, f'Page {self.page_no()}', align='R')
            self.set_text_color(0, 0, 0)

def draw_header_title(pdf, title):
    pdf.set_font('helvetica', 'B', 18)
    pdf.set_text_color(46, 107, 63) # Deep Green
    pdf.cell(0, 10, title, ln=True)
    pdf.set_text_color(0, 0, 0)
    pdf.ln(1)

def draw_section_heading(pdf, title):
    pdf.set_font('helvetica', 'B', 16)
    pdf.set_text_color(46, 107, 63) # Deep Green
    pdf.cell(0, 9, title, ln=True)
    pdf.set_text_color(0, 0, 0)
    pdf.ln(1)

def draw_subsection_heading(pdf, title):
    pdf.set_font('helvetica', 'B', 11)
    pdf.set_text_color(25, 25, 25)
    pdf.cell(0, 7, title, ln=True)
    pdf.ln(0.5)

def draw_paragraph(pdf, text, spacing=4.5):
    pdf.set_font('helvetica', '', 9.5)
    pdf.set_text_color(15, 15, 15)
    pdf.multi_cell(0, spacing, text)
    pdf.ln(1.5)

def draw_bullet(pdf, title, text, spacing=4.2):
    pdf.set_font('helvetica', '', 9.5)
    x = pdf.get_x()
    y = pdf.get_y()
    pdf.set_font('helvetica', 'B', 9.5)
    bullet_prefix = chr(149) + " " # bullet
    full_str = f"  {bullet_prefix}{title}: " if title else f"  {bullet_prefix}"
    pdf.set_font('helvetica', 'B', 9.5)
    # Using simple bullet format
    pdf.write(spacing, full_str)
    pdf.set_font('helvetica', '', 9.5)
    pdf.write(spacing, text + "\n")
    pdf.ln(1)

print("Helper functions defined.")
