"""
build_presentation_simple.py
Creates a simple, clean, and easy-to-understand 8-slide presentation for:
'Domain-Specific Local AI Assistant'
AI Foundations — Group 13 | B.Tech CSE AIML | Lovely Professional University
"""

import os
import sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LOGO_PATH = os.path.join(BASE_DIR, "lpu_logo.png")
TOTAL_SLIDES = 8

# Colors
COLOR_NAVY = RGBColor(27, 42, 74)        # #1B2A4A (Dark Navy)
COLOR_ORANGE = RGBColor(232, 93, 4)      # #E85D04 (LPU Accent Orange)
COLOR_BLUE = RGBColor(2, 132, 199)       # #0284C7 (Friendly Blue)
COLOR_DARK_TEXT = RGBColor(15, 23, 42)   # #0F172A (Readable Dark)
COLOR_MUTED = RGBColor(71, 85, 105)      # #475569 (Secondary Text)
COLOR_BG_CARD = RGBColor(255, 255, 255)  # Pure White
COLOR_BORDER = RGBColor(226, 232, 240)   # Clean Border
COLOR_GREEN = RGBColor(22, 163, 74)      # Success Green
COLOR_PURPLE = RGBColor(124, 58, 237)    # Accent Purple
COLOR_RED = RGBColor(220, 38, 38)        # Warning Red


def build_simple_deck():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    def add_simple_header(slide, title, category, slide_num):
        # Header background banner
        hb = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(1.15))
        hb.fill.solid()
        hb.fill.fore_color.rgb = RGBColor(241, 245, 249)
        hb.line.color.rgb = COLOR_BORDER
        hb.line.width = Pt(1)

        # Orange accent strip
        ab = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.08))
        ab.fill.solid()
        ab.fill.fore_color.rgb = COLOR_ORANGE
        ab.line.fill.background()

        # Text Frame
        tb = slide.shapes.add_textbox(Inches(0.8), Inches(0.14), Inches(9.8), Inches(0.9))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0

        p_cat = tf.paragraphs[0]
        p_cat.text = category.upper()
        p_cat.font.name = "Arial"
        p_cat.font.size = Pt(10)
        p_cat.font.bold = True
        p_cat.font.color.rgb = COLOR_ORANGE

        p_title = tf.add_paragraph()
        p_title.text = title
        p_title.font.name = "Arial"
        p_title.font.size = Pt(21)
        p_title.font.bold = True
        p_title.font.color.rgb = COLOR_NAVY

        # LPU logo top-right
        if os.path.exists(LOGO_PATH):
            slide.shapes.add_picture(LOGO_PATH, Inches(11.0), Inches(0.18), height=Inches(0.72))

        # Bottom footer line
        fl = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(7.05), Inches(11.733), Inches(0.02))
        fl.fill.solid()
        fl.fill.fore_color.rgb = COLOR_BORDER
        fl.line.fill.background()

        # Footer text
        ftb = slide.shapes.add_textbox(Inches(0.8), Inches(7.1), Inches(10.5), Inches(0.35))
        ftf = ftb.text_frame
        ftf.margin_left = ftf.margin_top = ftf.margin_right = ftf.margin_bottom = 0
        fp = ftf.paragraphs[0]
        fp.text = "LPU AI Assistant | Group 13 | B.Tech CSE AIML | Lovely Professional University"
        fp.font.name = "Arial"
        fp.font.size = Pt(9.5)
        fp.font.color.rgb = COLOR_MUTED

        # Slide Number
        ntb = slide.shapes.add_textbox(Inches(11.5), Inches(7.1), Inches(1.033), Inches(0.35))
        ntf = ntb.text_frame
        ntf.margin_left = ntf.margin_top = ntf.margin_right = ntf.margin_bottom = 0
        np = ntf.paragraphs[0]
        np.text = f"{slide_num} / {TOTAL_SLIDES}"
        np.font.name = "Arial"
        np.font.size = Pt(9.5)
        np.font.bold = True
        np.font.color.rgb = COLOR_NAVY
        np.alignment = PP_ALIGN.RIGHT

    def add_clean_card(slide, left, top, width, height, title, points, icon="", top_bar_color=COLOR_BLUE):
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        card.fill.solid()
        card.fill.fore_color.rgb = COLOR_BG_CARD
        card.line.color.rgb = COLOR_BORDER
        card.line.width = Pt(1.5)

        # Top accent bar on card
        acc = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, Inches(0.08))
        acc.fill.solid()
        acc.fill.fore_color.rgb = top_bar_color
        acc.line.fill.background()

        tb = slide.shapes.add_textbox(left + Inches(0.25), top + Inches(0.2), width - Inches(0.5), height - Inches(0.35))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0

        p0 = tf.paragraphs[0]
        header_text = f"{icon}  {title}" if icon else title
        p0.text = header_text
        p0.font.name = "Arial"
        p0.font.size = Pt(15)
        p0.font.bold = True
        p0.font.color.rgb = COLOR_NAVY
        p0.space_after = Pt(12)

        for pt in points:
            p = tf.add_paragraph()
            p.text = f"•   {pt}"
            p.font.name = "Arial"
            p.font.size = Pt(12)
            p.font.color.rgb = COLOR_DARK_TEXT
            p.space_after = Pt(8)

    def add_big_stat(slide, left, top, width, height, big_text, title, desc, color=COLOR_BLUE):
        box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        box.fill.solid()
        box.fill.fore_color.rgb = RGBColor(248, 250, 252)
        box.line.color.rgb = color
        box.line.width = Pt(1.5)

        tb = slide.shapes.add_textbox(left + Inches(0.15), top + Inches(0.12), width - Inches(0.3), height - Inches(0.24))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0

        p1 = tf.paragraphs[0]
        p1.text = big_text
        p1.font.name = "Arial"
        p1.font.size = Pt(26)
        p1.font.bold = True
        p1.font.color.rgb = color
        p1.alignment = PP_ALIGN.CENTER

        p2 = tf.add_paragraph()
        p2.text = title
        p2.font.name = "Arial"
        p2.font.size = Pt(11)
        p2.font.bold = True
        p2.font.color.rgb = COLOR_NAVY
        p2.alignment = PP_ALIGN.CENTER
        p2.space_before = Pt(2)

        if desc:
            p3 = tf.add_paragraph()
            p3.text = desc
            p3.font.name = "Arial"
            p3.font.size = Pt(8.5)
            p3.font.color.rgb = COLOR_MUTED
            p3.alignment = PP_ALIGN.CENTER
            p3.space_before = Pt(1)

    # =========================================================================
    # SLIDE 1: COVER SLIDE (CLEAN & MODERN)
    # =========================================================================
    s1 = prs.slides.add_slide(blank_layout)

    # Dark Navy Hero Background
    bg1 = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(7.5))
    bg1.fill.solid()
    bg1.fill.fore_color.rgb = COLOR_NAVY
    bg1.line.fill.background()

    # Top & Bottom orange stripes
    b1_t = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.12))
    b1_t.fill.solid()
    b1_t.fill.fore_color.rgb = COLOR_ORANGE
    b1_t.line.fill.background()

    b1_b = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(7.38), Inches(13.333), Inches(0.12))
    b1_b.fill.solid()
    b1_b.fill.fore_color.rgb = COLOR_ORANGE
    b1_b.line.fill.background()

    # White container for LPU Logo
    logo_bg = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(4.766), Inches(0.65), Inches(3.8), Inches(1.25))
    logo_bg.fill.solid()
    logo_bg.fill.fore_color.rgb = RGBColor(255, 255, 255)
    logo_bg.line.fill.background()

    if os.path.exists(LOGO_PATH):
        s1.shapes.add_picture(LOGO_PATH, Inches(4.966), Inches(0.75), width=Inches(3.4))

    # Project Title
    tb_t = s1.shapes.add_textbox(Inches(1.0), Inches(2.2), Inches(11.333), Inches(2.3))
    tft = tb_t.text_frame
    tft.word_wrap = True
    tft.margin_left = tft.margin_top = tft.margin_right = tft.margin_bottom = 0

    p_badge = tft.paragraphs[0]
    p_badge.text = "AI FOUNDATIONS — CAPSTONE PROJECT"
    p_badge.font.name = "Arial"
    p_badge.font.size = Pt(11.5)
    p_badge.font.bold = True
    p_badge.font.color.rgb = COLOR_ORANGE
    p_badge.alignment = PP_ALIGN.CENTER
    p_badge.space_after = Pt(6)

    p_main = tft.add_paragraph()
    p_main.text = "DOMAIN-SPECIFIC LOCAL AI ASSISTANT"
    p_main.font.name = "Arial"
    p_main.font.size = Pt(28)
    p_main.font.bold = True
    p_main.font.color.rgb = RGBColor(255, 255, 255)
    p_main.alignment = PP_ALIGN.CENTER
    p_main.space_after = Pt(8)

    p_desc = tft.add_paragraph()
    p_desc.text = "A Fast, Private, and Offline Academic Policy Guide for University Students"
    p_desc.font.name = "Arial"
    p_desc.font.size = Pt(14)
    p_desc.font.color.rgb = RGBColor(203, 213, 225)
    p_desc.alignment = PP_ALIGN.CENTER

    # Team Box (Left)
    card_team = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.5), Inches(4.8), Inches(4.8), Inches(2.2))
    card_team.fill.solid()
    card_team.fill.fore_color.rgb = RGBColor(30, 41, 59)
    card_team.line.color.rgb = RGBColor(51, 65, 85)
    card_team.line.width = Pt(1)

    tb_tm = s1.shapes.add_textbox(Inches(1.7), Inches(4.9), Inches(4.4), Inches(2.0))
    tftm = tb_tm.text_frame
    tftm.word_wrap = True
    ptmh = tftm.paragraphs[0]
    ptmh.text = "PROJECT TEAM (GROUP 13)"
    ptmh.font.name = "Arial"
    ptmh.font.size = Pt(11)
    ptmh.font.bold = True
    ptmh.font.color.rgb = COLOR_ORANGE
    ptmh.space_after = Pt(6)

    for m in [
        "Mohit Prashar  (Reg. No. 12524218)",
        "Lokesh Datta  (Reg. No. 12522332)",
        "Hassil  (Reg. No. 12522691)",
    ]:
        pm = tftm.add_paragraph()
        pm.text = f"•  {m}"
        pm.font.name = "Arial"
        pm.font.size = Pt(11)
        pm.font.color.rgb = RGBColor(241, 245, 249)
        pm.space_after = Pt(4)

    # Department & Mentor Box (Right)
    card_dept = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.033), Inches(4.8), Inches(4.8), Inches(2.2))
    card_dept.fill.solid()
    card_dept.fill.fore_color.rgb = RGBColor(30, 41, 59)
    card_dept.line.color.rgb = RGBColor(51, 65, 85)
    card_dept.line.width = Pt(1)

    tb_dp = s1.shapes.add_textbox(Inches(7.233), Inches(4.9), Inches(4.4), Inches(2.0))
    tfdp = tb_dp.text_frame
    tfdp.word_wrap = True
    pdph = tfdp.paragraphs[0]
    pdph.text = "ACADEMIC DETAILS"
    pdph.font.name = "Arial"
    pdph.font.size = Pt(11)
    pdph.font.bold = True
    pdph.font.color.rgb = COLOR_BLUE
    pdph.space_after = Pt(6)

    for a in [
        "Course: AI Foundations",
        "Program: B.Tech CSE (AIML)",
        "Project Mentor: Priyanshi Saxena",
        "Institution: Lovely Professional University",
    ]:
        pa = tfdp.add_paragraph()
        pa.text = f"•  {a}"
        pa.font.name = "Arial"
        pa.font.size = Pt(11)
        pa.font.color.rgb = RGBColor(241, 245, 249)
        pa.space_after = Pt(4)

    # =========================================================================
    # SLIDE 2: WHY WE BUILT THIS (THE PROBLEM & SOLUTION)
    # =========================================================================
    s2 = prs.slides.add_slide(blank_layout)
    add_simple_header(s2, "Why We Built This: The Problem & Our Solution", "BACKGROUND", 2)

    add_clean_card(s2, Inches(0.8), Inches(1.4), Inches(5.6), Inches(4.2),
                   "The Common Problems Students Face",
                   [
                       "Confusing Rulebooks: University rules for attendance, grading, hostels, and placements are spread across 100+ pages of PDFs.",
                       "Unreliable Online AI: Regular ChatGPT or Gemini don't know exact LPU rules and often make up fake answers (hallucinations).",
                       "Privacy Concerns: Sending student details and roll numbers to online cloud servers risks leaking private data.",
                       "Internet Dependency: Cloud tools fail during campus internet slowdowns or exam-day traffic jams."
                   ], icon="⚠️", top_bar_color=COLOR_RED)

    add_clean_card(s2, Inches(6.933), Inches(1.4), Inches(5.6), Inches(4.2),
                   "Our Simple Solution: The Local AI Assistant",
                   [
                       "100% Offline & Free: Runs directly on a regular student laptop. No internet bills, no cloud subscriptions.",
                       "Always Accurate: Ingests official university handbooks to answer only with verified facts and exact citations.",
                       "Total Data Privacy: Automatically hides your phone number, email, and registration number.",
                       "Super Fast: Gives instant answers in less than 0.01 seconds for popular student questions."
                   ], icon="💡", top_bar_color=COLOR_GREEN)

    # 4 Quick Stat Cards
    add_big_stat(s2, Inches(0.8), Inches(5.8), Inches(2.7), Inches(1.05), "100%", "Offline & Private", "Zero data leaves your laptop", COLOR_GREEN)
    add_big_stat(s2, Inches(3.8), Inches(5.8), Inches(2.7), Inches(1.05), "0.005s", "Instant Answers", "Fast cache for common FAQs", COLOR_PURPLE)
    add_big_stat(s2, Inches(6.8), Inches(5.8), Inches(2.7), Inches(1.05), "190+", "Official Rule Chunks", "Verified university guidelines", COLOR_ORANGE)
    add_big_stat(s2, Inches(9.8), Inches(5.8), Inches(2.7), Inches(1.05), "16 GB", "Standard Laptop RAM", "Runs without expensive GPU", COLOR_BLUE)

    # =========================================================================
    # SLIDE 3: WHAT THE ASSISTANT CAN DO
    # =========================================================================
    s3 = prs.slides.add_slide(blank_layout)
    add_simple_header(s3, "What Can This Assistant Do For You?", "CORE FEATURES", 3)

    add_clean_card(s3, Inches(0.8), Inches(1.4), Inches(3.6), Inches(5.4),
                   "Academics & Attendance",
                   [
                       "75% Attendance Rule: Explains the mandatory 75% rule, medical leaves, and debarment warnings.",
                       "Grades & CGPA: Explains Continuous Assessment (CA), MTE, ETE, and relative grading curves.",
                       "Exam Doubts: Instant answers on re-evaluation, scrutiny fees, and grade improvement steps."
                   ], icon="🎓", top_bar_color=COLOR_ORANGE)

    add_clean_card(s3, Inches(4.866), Inches(1.4), Inches(3.6), Inches(5.4),
                   "Campus & Hostel Rules",
                   [
                       "Hostel Curfew Hours: Details exact turnstile gate in-timings and late entry fines.",
                       "Leave Permissions: Explains how to apply for day passes and night leaves via UMS.",
                       "Discipline Code: Outlines campus anti-ragging policies, noise rules, and emergency medical contacts."
                   ], icon="🏢", top_bar_color=COLOR_BLUE)

    add_clean_card(s3, Inches(8.933), Inches(1.4), Inches(3.6), Inches(5.4),
                   "Placements & Beyond",
                   [
                       "PEP Modules: Clarifies mandatory aptitude and soft skills training requirements.",
                       "Placement Eligibility: Details minimum CGPA cut-offs for Super Dream and Core companies.",
                       "Other Universities: Also knows major rules for IITs, NITs, Delhi University, VIT, and BITS Pilani!"
                   ], icon="💼", top_bar_color=COLOR_GREEN)

    # =========================================================================
    # SLIDE 4: HOW IT WORKS (IN 4 SIMPLE STEPS)
    # =========================================================================
    s4 = prs.slides.add_slide(blank_layout)
    add_simple_header(s4, "How It Works: The 4-Step Journey", "WORKFLOW", 4)

    steps = [
        ("Step 1: Ask Question", "Student types a question in plain English (e.g., 'What is the attendance rule at LPU?') into the clean web screen.", "💬", COLOR_BLUE),
        ("Step 2: Privacy Shield", "The system instantly hides personal details like your phone number and student roll number to protect privacy.", "🛡️", COLOR_PURPLE),
        ("Step 3: Book Search (RAG)", "Instead of making things up, the AI searches 190+ sections of official university rulebooks to find the exact rule.", "📚", COLOR_ORANGE),
        ("Step 4: Clear Answer", "The local AI explains the rule simply, in under 15 seconds, and shows you the official document source as proof!", "✅", COLOR_GREEN),
    ]

    for idx, (head, desc, icon, col) in enumerate(steps):
        left_pos = Inches(0.8 + idx * 2.98)
        card = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left_pos, Inches(1.5), Inches(2.8), Inches(4.1))
        card.fill.solid()
        card.fill.fore_color.rgb = COLOR_BG_CARD
        card.line.color.rgb = COLOR_BORDER
        card.line.width = Pt(1.5)

        # Top bar
        acc = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left_pos, Inches(1.5), Inches(2.8), Inches(0.08))
        acc.fill.solid()
        acc.fill.fore_color.rgb = col
        acc.line.fill.background()

        tb = s4.shapes.add_textbox(left_pos + Inches(0.2), Inches(1.7), Inches(2.4), Inches(3.7))
        tf = tb.text_frame
        tf.word_wrap = True

        p1 = tf.paragraphs[0]
        p1.text = f"{icon}  {head}"
        p1.font.name = "Arial"
        p1.font.size = Pt(14)
        p1.font.bold = True
        p1.font.color.rgb = COLOR_NAVY
        p1.space_after = Pt(12)

        p2 = tf.add_paragraph()
        p2.text = desc
        p2.font.name = "Arial"
        p2.font.size = Pt(12)
        p2.font.color.rgb = COLOR_DARK_TEXT

    # Bottom summary banner
    banner = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(5.8), Inches(11.733), Inches(1.05))
    banner.fill.solid()
    banner.fill.fore_color.rgb = RGBColor(241, 245, 249)
    banner.line.color.rgb = COLOR_BORDER
    banner.line.width = Pt(1)

    btb = s4.shapes.add_textbox(Inches(1.0), Inches(5.88), Inches(11.333), Inches(0.85))
    btf = btb.text_frame
    btf.word_wrap = True
    bp = btf.paragraphs[0]
    bp.text = "⭐ Key takeaway: The AI never guesses. It always looks up official rule documents first, guaranteeing 100% factual and grounded answers!"
    bp.font.name = "Arial"
    bp.font.size = Pt(12)
    bp.font.bold = True
    bp.font.color.rgb = COLOR_NAVY
    bp.alignment = PP_ALIGN.CENTER

    # =========================================================================
    # SLIDE 5: THE 3 BIG ADVANTAGES (EXPLAINED SIMPLY)
    # =========================================================================
    s5 = prs.slides.add_slide(blank_layout)
    add_simple_header(s5, "The 3 Big Superpowers of Our System", "KEY ADVANTAGES", 5)

    add_clean_card(s5, Inches(0.8), Inches(1.4), Inches(3.6), Inches(5.4),
                   "1. Smart Book Search",
                   [
                       "How it helps: Regular AI models guess when they don't know. Our AI uses RAG (Retrieval-Augmented Generation).",
                       "What that means: It works like an open-book exam! It reads the official rulebook first, then writes the answer.",
                       "Result: Zero fake rules, complete confidence, and official citations every time."
                   ], icon="📖", top_bar_color=COLOR_ORANGE)

    add_clean_card(s5, Inches(4.866), Inches(1.4), Inches(3.6), Inches(5.4),
                   "2. Instant Memory (Cache)",
                   [
                       "How it helps: During exam weeks, hundreds of students ask the same question: 'What is the attendance rule?'",
                       "What that means: The AI saves the verified answer in an instant memory bank.",
                       "Result: The next 100 students get their answer in 0.005 seconds without loading the laptop processor!"
                   ], icon="⚡", top_bar_color=COLOR_PURPLE)

    add_clean_card(s5, Inches(8.933), Inches(1.4), Inches(3.6), Inches(5.4),
                   "3. Privacy Shield",
                   [
                       "How it helps: Students often accidentally paste their phone numbers, emails, or roll numbers into chat prompts.",
                       "What that means: An automated filter spots this info and hides it before processing.",
                       "Result: Your personal data stays 100% private and never leaves your laptop."
                   ], icon="🛡️", top_bar_color=COLOR_GREEN)

    # =========================================================================
    # SLIDE 6: PERFORMANCE COMPARISON (WHICH AI MODEL IS BEST?)
    # =========================================================================
    s6 = prs.slides.add_slide(blank_layout)
    add_simple_header(s6, "Testing 3 AI Models: Which One is the Winner?", "TEST RESULTS", 6)

    # Comparison Table
    headers = ["AI Model", "Model Size", "Speed (Words/Sec)", "Average Time", "Verdict"]
    rows = [
        ["🥇 Phi-3 Mini", "3.8 Billion", "15 words/sec", "15.4 seconds", "🏆 WINNER (Fastest & Lightest)"],
        ["🥈 Mistral 7B", "7.2 Billion", "6 words/sec", "23.3 seconds", "Detailed but slower on CPU"],
        ["🥉 Llama 3.1 8B", "8.0 Billion", "5 words/sec", "35.9 seconds", "Heavy, takes more battery"]
    ]
    col_w = [Inches(2.2), Inches(1.6), Inches(2.2), Inches(1.8), Inches(3.6)]

    tb_s6 = s6.shapes.add_table(4, 5, Inches(0.8), Inches(1.4), Inches(11.4), Inches(2.2))
    tbl6 = tb_s6.table
    for i, w in enumerate(col_w):
        tbl6.columns[i].width = w

    for col_idx, h in enumerate(headers):
        cell = tbl6.cell(0, col_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = COLOR_NAVY
        p = cell.text_frame.paragraphs[0]
        p.text = h
        p.font.name = "Arial"
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = RGBColor(255, 255, 255)
        p.alignment = PP_ALIGN.CENTER

    for row_idx, r in enumerate(rows):
        bg = RGBColor(241, 245, 249) if row_idx % 2 == 1 else RGBColor(255, 255, 255)
        for col_idx, val in enumerate(r):
            cell = tbl6.cell(row_idx + 1, col_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = bg
            p = cell.text_frame.paragraphs[0]
            p.text = val
            p.font.name = "Arial"
            p.font.size = Pt(11)
            p.font.bold = (col_idx == 0 or "WINNER" in val)
            if "WINNER" in val:
                p.font.color.rgb = COLOR_GREEN
            elif col_idx == 0:
                p.font.color.rgb = COLOR_NAVY
            else:
                p.font.color.rgb = COLOR_DARK_TEXT
            p.alignment = PP_ALIGN.CENTER

    # Takeaway cards below table
    add_clean_card(s6, Inches(0.8), Inches(3.9), Inches(5.6), Inches(2.9),
                   "Why Phi-3 Mini Won the Test",
                   [
                       "2.4x Faster: Outputs 15 words per second on a regular student laptop without an expensive graphics card.",
                       "Accurate Answers: Achieved over 95% of the accuracy of much larger models.",
                       "Battery Friendly: Uses very little RAM (around 3.9 GB), leaving plenty of memory for other apps."
                   ], icon="🏆", top_bar_color=COLOR_GREEN)

    add_clean_card(s6, Inches(6.933), Inches(3.9), Inches(5.6), Inches(2.9),
                   "What This Means for Students",
                   [
                       "No Costly Hardware Needed: You don't need a ₹1,00,000 gaming laptop to run high-quality AI.",
                       "Smooth Offline Chat: Responses take just ~15 seconds for new questions, and 0.005 seconds for cached FAQs.",
                       "100% Free Forever: Never pay a monthly subscription fee to check your attendance or grading rules."
                   ], icon="🎯", top_bar_color=COLOR_BLUE)

    # =========================================================================
    # SLIDE 7: EASY 1-CLICK LAUNCH (FOR NON-TECH USERS)
    # =========================================================================
    s7 = prs.slides.add_slide(blank_layout)
    add_simple_header(s7, "Easy 1-Click Launch: Anyone Can Use It!", "USER EXPERIENCE", 7)

    add_clean_card(s7, Inches(0.8), Inches(1.4), Inches(5.6), Inches(5.4),
                   "Simple Desktop Icon: No Commands Needed",
                   [
                       "Zero Coding Required: You do NOT need to open command prompts, install Python packages, or type terminal commands.",
                       "1-Click Desktop Icon: Just double-click the 'LPU_AI_Assistant.bat' file on your Desktop!",
                       "What happens automatically:",
                       "  1. Turns on the local AI brain in the background.",
                       "  2. Opens the chat interface in your favorite web browser.",
                       "  3. Ready to chat in under 3 seconds!",
                       "Self-Healing: Even if your computer restarts, double-clicking the icon automatically starts all background services."
                   ], icon="🖱️", top_bar_color=COLOR_GREEN)

    add_clean_card(s7, Inches(6.933), Inches(1.4), Inches(5.6), Inches(5.4),
                   "Clean, Friendly Web Chat Interface",
                   [
                       "Simple Chat Box: Type your question just like chatting on WhatsApp or ChatGPT.",
                       "Model Switcher: Easily pick between Phi-3 (Speed) or Mistral (Deep explanations) with one click.",
                       "Verified Source Badges: Click on any answer to see which page and chapter of the university handbook it came from.",
                       "Speed Badges: See exactly how many seconds it took to answer and whether it was an instant cache hit.",
                       "Feature Toggles: Turn privacy filters and caching on/off whenever you want."
                   ], icon="💻", top_bar_color=COLOR_BLUE)

    # =========================================================================
    # SLIDE 8: SUMMARY, TEAM & CONCLUSION
    # =========================================================================
    s8 = prs.slides.add_slide(blank_layout)

    # Dark Navy Hero Background
    bg8 = s8.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(7.5))
    bg8.fill.solid()
    bg8.fill.fore_color.rgb = COLOR_NAVY
    bg8.line.fill.background()

    b8_t = s8.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.12))
    b8_t.fill.solid()
    b8_t.fill.fore_color.rgb = COLOR_ORANGE
    b8_t.line.fill.background()

    b8_b = s8.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(7.38), Inches(13.333), Inches(0.12))
    b8_b.fill.solid()
    b8_b.fill.fore_color.rgb = COLOR_ORANGE
    b8_b.line.fill.background()

    tb8 = s8.shapes.add_textbox(Inches(1.0), Inches(0.7), Inches(11.333), Inches(1.4))
    tf8 = tb8.text_frame
    tf8.word_wrap = True
    p8_sub = tf8.paragraphs[0]
    p8_sub.text = "PROJECT SUMMARY & CONCLUSION"
    p8_sub.font.name = "Arial"
    p8_sub.font.size = Pt(12)
    p8_sub.font.bold = True
    p8_sub.font.color.rgb = COLOR_ORANGE
    p8_sub.alignment = PP_ALIGN.CENTER
    p8_sub.space_after = Pt(4)

    p8_t = tf8.add_paragraph()
    p8_t.text = "In Summary: Fast, Private, and Accurate Academic AI"
    p8_t.font.name = "Arial"
    p8_t.font.size = Pt(24)
    p8_t.font.bold = True
    p8_t.font.color.rgb = RGBColor(255, 255, 255)
    p8_t.alignment = PP_ALIGN.CENTER

    # 4 Simple Key Takeaway Cards
    takeaways = [
        ("100% Free & Offline", "Runs entirely on your laptop. No internet, no API fees, no subscriptions.", "💻", COLOR_GREEN),
        ("Grounded in Facts", "Searches 190+ official rule sections. No fake rules or hallucinations.", "📚", COLOR_ORANGE),
        ("Complete Privacy", "Hides roll numbers and phone numbers automatically before answering.", "🔒", COLOR_PURPLE),
        ("Instant FAQ Answers", "Answers common student questions in 0.005 seconds with smart caching.", "⚡", COLOR_BLUE),
    ]

    for idx, (head, desc, icon, col) in enumerate(takeaways):
        left_pos = Inches(0.8 + idx * 2.98)
        card_t = s8.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left_pos, Inches(2.1), Inches(2.8), Inches(2.35))
        card_t.fill.solid()
        card_t.fill.fore_color.rgb = RGBColor(30, 41, 59)
        card_t.line.color.rgb = col
        card_t.line.width = Pt(1.5)

        tb = s8.shapes.add_textbox(left_pos + Inches(0.15), Inches(2.25), Inches(2.5), Inches(2.05))
        tf = tb.text_frame
        tf.word_wrap = True
        pt = tf.paragraphs[0]
        pt.text = f"{icon} {head}"
        pt.font.name = "Arial"
        pt.font.size = Pt(12.5)
        pt.font.bold = True
        pt.font.color.rgb = col
        pt.space_after = Pt(6)

        pd = tf.add_paragraph()
        pd.text = desc
        pd.font.name = "Arial"
        pd.font.size = Pt(10.5)
        pd.font.color.rgb = RGBColor(203, 213, 225)

    # Bottom Contact & Q&A Box
    qa_card = s8.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.5), Inches(4.75), Inches(10.333), Inches(2.25))
    qa_card.fill.solid()
    qa_card.fill.fore_color.rgb = RGBColor(15, 23, 42)
    qa_card.line.color.rgb = RGBColor(51, 65, 85)
    qa_card.line.width = Pt(1)

    qa_tb = s8.shapes.add_textbox(Inches(1.8), Inches(4.9), Inches(9.733), Inches(1.95))
    qtf = qa_tb.text_frame
    qtf.word_wrap = True
    qp1 = qtf.paragraphs[0]
    qp1.text = "Thank You! We are happy to answer any questions."
    qp1.font.name = "Arial"
    qp1.font.size = Pt(20)
    qp1.font.bold = True
    qp1.font.color.rgb = COLOR_ORANGE
    qp1.alignment = PP_ALIGN.CENTER
    qp1.space_after = Pt(6)

    qp2 = qtf.add_paragraph()
    qp2.text = "Mohit Prashar (12524218)   |   Lokesh Datta (12522332)   |   Hassil (12522691)"
    qp2.font.name = "Arial"
    qp2.font.size = Pt(12.5)
    qp2.font.bold = True
    qp2.font.color.rgb = RGBColor(255, 255, 255)
    qp2.alignment = PP_ALIGN.CENTER
    qp2.space_after = Pt(4)

    qp3 = qtf.add_paragraph()
    qp3.text = "AI Foundations — Group 13  •  B.Tech CSE AIML  •  Project Mentor: Priyanshi Saxena"
    qp3.font.name = "Arial"
    qp3.font.size = Pt(11)
    qp3.font.color.rgb = RGBColor(148, 163, 184)
    qp3.alignment = PP_ALIGN.CENTER
    qp3.space_after = Pt(4)

    qp4 = qtf.add_paragraph()
    qp4.text = "Lovely Professional University, Punjab"
    qp4.font.name = "Arial"
    qp4.font.size = Pt(10.5)
    qp4.font.bold = True
    qp4.font.color.rgb = COLOR_BLUE
    qp4.alignment = PP_ALIGN.CENTER

    # Save presentation
    out_proj = os.path.join(BASE_DIR, "Domain_Specific_Local_LLM_Assistant_Simple.pptx")
    prs.save(out_proj)
    print(f"Saved simple presentation to: {out_proj}")

    desktop_dir = os.path.join(os.environ.get("USERPROFILE", "C:\\Users\\Mohit"), "Desktop")
    out_desktop = os.path.join(desktop_dir, "Domain_Specific_Local_LLM_Assistant_Simple.pptx")
    prs.save(out_desktop)
    print(f"Saved simple presentation to Desktop: {out_desktop}")

    print("SUCCESS: 8-slide simple presentation created successfully!")


if __name__ == "__main__":
    build_simple_deck()
