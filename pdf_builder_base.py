import os
import sys
from fpdf import FPDF

class CompleteProjectReport(FPDF):
    def __init__(self):
        super().__init__(orientation='P', unit='mm', format='A4')
        self.set_auto_page_break(auto=False)
        self.set_margins(left=20, top=20, right=20)
        
        # Add TrueType Unicode Fonts
        self.add_font('Arial', '', r'C:\Windows\Fonts\arial.ttf')
        self.add_font('Arial', 'B', r'C:\Windows\Fonts\arialbd.ttf')
        self.add_font('Arial', 'I', r'C:\Windows\Fonts\ariali.ttf')
        self.add_font('CourierUni', '', r'C:\Windows\Fonts\cour.ttf')
        self.add_font('CourierUni', 'B', r'C:\Windows\Fonts\courbd.ttf')
        
    def footer(self):
        # Footer on pages 3 to 18
        if self.page_no() >= 3:
            self.set_y(-18)
            self.set_draw_color(200, 200, 200)
            self.set_line_width(0.3)
            self.line(20, 280, 190, 280)
            
            self.set_font('Arial', '', 8)
            self.set_text_color(100, 100, 100)
            self.set_y(-15)
            self.cell(125, 6, 'Domain-Specific Local LLM Assistant with Guardrails and Offline Deployment', align='L')
            self.cell(45, 6, f'Page {self.page_no()}', align='R')
            self.set_text_color(0, 0, 0)

    def add_page_header_text(self):
        self.set_y(18)
        self.set_font('Arial', '', 8)
        self.set_text_color(100, 100, 100)
        self.cell(125, 5, 'Domain-Specific Local LLM Assistant with Guardrails and Offline Deployment', align='L')
        self.cell(45, 5, f'Page {self.page_no()}', align='R')
        self.set_text_color(0, 0, 0)
        self.ln(6)

    def heading_1(self, text):
        self.set_font('Arial', 'B', 17)
        self.set_text_color(46, 107, 63) # Deep green
        self.cell(0, 9, text, new_x='LMARGIN', new_y='NEXT')
        self.set_text_color(0, 0, 0)
        self.ln(1)

    def heading_2(self, text):
        self.set_font('Arial', 'B', 11)
        self.set_text_color(25, 25, 25)
        self.cell(0, 6.5, text, new_x='LMARGIN', new_y='NEXT')
        self.ln(0.5)

    def body_p(self, text, spacing=4.2):
        self.set_font('Arial', '', 9.2)
        self.set_text_color(20, 20, 20)
        self.multi_cell(0, spacing, text)
        self.ln(1.5)

    def bullet_item(self, bold_prefix, text, spacing=4.0):
        self.set_font('Arial', '', 9.2)
        self.set_text_color(20, 20, 20)
        bullet = "• "
        self.set_font('Arial', 'B', 9.2)
        self.write(spacing, f"{bullet}{bold_prefix}: " if bold_prefix else f"{bullet}")
        self.set_font('Arial', '', 9.2)
        self.write(spacing, f"{text}\n")
        self.ln(1)

    def code_box(self, code_text, y_start=None):
        if y_start:
            self.set_y(y_start)
        self.set_font('CourierUni', '', 7.5)
        self.set_fill_color(248, 249, 250)
        self.set_draw_color(210, 210, 210)
        self.set_line_width(0.3)
        
        lines = code_text.strip().split('\n')
        h = len(lines) * 3.6 + 4
        x, y = self.get_x(), self.get_y()
        self.rect(x, y, 170, h, style='FD')
        self.set_xy(x + 2, y + 2)
        for l in lines:
            self.cell(166, 3.6, l, new_x='LMARGIN', new_y='NEXT')
        self.set_y(y + h + 2)
        self.set_font('Arial', '', 9.2)
