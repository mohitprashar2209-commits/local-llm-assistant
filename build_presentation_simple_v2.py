"""
build_presentation_simple_v2.py
Creates an updated, easy-to-understand 10-slide presentation including:
- System Architecture (with high-res diagram)
- Retrieval Pipeline (RAG & Knowledge Base)
- Security and Privacy (Multi-Layer Guardrails)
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
RESULTS_DIR = os.path.join(BASE_DIR, "results")
LOGO_PATH = os.path.join(BASE_DIR, "lpu_logo.png")
ARCH_IMG_PATH = os.path.join(RESULTS_DIR, "arch_diagram_hires.png")
TOTAL_SLIDES = 10

# Color Palette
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


def build_deck():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    def add_header(slide, title, category, slide_num):
        # Header banner box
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

    def add_card(slide, left, top, width, height, title, points, icon="", top_bar_color=COLOR_BLUE):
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

        tb = slide.shapes.add_textbox(left + Inches(0.22), top + Inches(0.18), width - Inches(0.44), height - Inches(0.32))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0

        p0 = tf.paragraphs[0]
        header_text = f"{icon}  {title}" if icon else title
        p0.text = header_text
        p0.font.name = "Arial"
        p0.font.size = Pt(14)
        p0.font.bold = True
        p0.font.color.rgb = COLOR_NAVY
        p0.space_after = Pt(10)

        for pt in points:
            p = tf.add_paragraph()
            p.text = f"•   {pt}"
            p.font.name = "Arial"
            p.font.size = Pt(11)
            p.font.color.rgb = COLOR_DARK_TEXT
            p.space_after = Pt(6)

    def add_stat_box(slide, left, top, width, height, big_text, title, desc, color=COLOR_BLUE):
        box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        box.fill.solid()
        box.fill.fore_color.rgb = RGBColor(248, 250, 252)
        box.line.color.rgb = color
        box.line.width = Pt(1.5)

        tb = slide.shapes.add_textbox(left + Inches(0.1), top + Inches(0.1), width - Inches(0.2), height - Inches(0.2))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0

        p1 = tf.paragraphs[0]
        p1.text = big_text
        p1.font.name = "Arial"
        p1.font.size = Pt(24)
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
    # SLIDE 1: COVER SLIDE
    # =========================================================================
    s1 = prs.slides.add_slide(blank_layout)

    # Dark Navy Hero Background
    bg1 = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(7.5))
    bg1.fill.solid()
    bg1.fill.fore_color.rgb = COLOR_NAVY
    bg1.line.fill.background()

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

    # Title & Subtitle Box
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
    p_desc.text = "A Grounded, Fast & Private Academic Guide with Multi-Layer Security"
    p_desc.font.name = "Arial"
    p_desc.font.size = Pt(14)
    p_desc.font.color.rgb = RGBColor(203, 213, 225)
    p_desc.alignment = PP_ALIGN.CENTER

    # Team Card (Left)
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

    # Mentor & Dept Box (Right)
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
    # SLIDE 2: BACKGROUND: WHY WE BUILT THIS
    # =========================================================================
    s2 = prs.slides.add_slide(blank_layout)
    add_header(s2, "Why We Built This: The Problem & Our Solution", "BACKGROUND", 2)

    add_card(s2, Inches(0.8), Inches(1.4), Inches(5.6), Inches(4.2),
             "The Challenges with Cloud AI",
             [
                 "Rulebook Confusion: University policies for attendance, grading, and hostels span 100+ pages of dense PDFs.",
                 "Fake Answers (Hallucinations): Public online tools like ChatGPT do not know exact LPU rules and often make up inaccurate policies.",
                 "Data Privacy Risks: Sending student roll numbers and phone numbers to external cloud servers risks leaking private information.",
                 "Network Downtime: Cloud APIs stop working during campus Wi-Fi choke points or exam-day traffic."
             ], icon="⚠️", top_bar_color=COLOR_RED)

    add_card(s2, Inches(6.933), Inches(1.4), Inches(5.6), Inches(4.2),
             "Our Solution: The Local AI Assistant",
             [
                 "100% Free & Offline: Runs entirely on a standard 16GB RAM student laptop without needing internet or paid APIs.",
                 "Factually Grounded: Ingests official university handbooks to give verified answers with exact section citations.",
                 "Full Privacy Protection: Automatically strips student roll numbers, phone numbers, and emails before answering.",
                 "Ultra-Fast Answers: Answers frequent student questions in less than 0.005 seconds using smart local caching."
             ], icon="💡", top_bar_color=COLOR_GREEN)

    add_stat_box(s2, Inches(0.8), Inches(5.8), Inches(2.7), Inches(1.05), "100%", "Offline Sovereignty", "Zero data leaves laptop", COLOR_GREEN)
    add_stat_box(s2, Inches(3.8), Inches(5.8), Inches(2.7), Inches(1.05), "< 0.005s", "Instant Memory", "Sub-millisecond FAQ hits", COLOR_PURPLE)
    add_stat_box(s2, Inches(6.8), Inches(5.8), Inches(2.7), Inches(1.05), "190+", "Official Rule Chunks", "Verified university guidelines", COLOR_ORANGE)
    add_stat_box(s2, Inches(9.8), Inches(5.8), Inches(2.7), Inches(1.05), "16 GB", "Standard Laptop RAM", "Runs without expensive GPU", COLOR_BLUE)

    # =========================================================================
    # SLIDE 3: SYSTEM ARCHITECTURE & DATA FLOW (REQUESTED!)
    # =========================================================================
    s3 = prs.slides.add_slide(blank_layout)
    add_header(s3, "System Architecture: End-to-End Data Flow", "SYSTEM DESIGN", 3)

    add_card(s3, Inches(0.8), Inches(1.4), Inches(4.8), Inches(5.45),
             "How Data Moves Through the System",
             [
                 "1. Student Input: User asks a question in plain English via the clean Streamlit web chat.",
                 "2. Input Guardrail: Validates length (10-1500 chars) and stops adversarial prompt injection / jailbreaks.",
                 "3. Privacy Filter: Masks student roll numbers, phone numbers, and emails into safe tokens.",
                 "4. Instant Cache Lookup: Searches SQLite database. If asked before, returns answer in under 5 milliseconds!",
                 "5. Rulebook Search (RAG): Pulls the top-3 most relevant clauses from the 190+ ChromaDB vector store.",
                 "6. Local AI Brain: Microsoft Phi-3 Mini reads the retrieved rules and writes a clear, concise answer.",
                 "7. Output Guardrail: Inspects the answer for safety, tone, and prevents any system prompt leaks."
             ], icon="⚙️", top_bar_color=COLOR_PURPLE)

    # Right side: Embedded high-resolution architecture diagram
    if os.path.exists(ARCH_IMG_PATH):
        diag_bg = s3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(5.8), Inches(1.4), Inches(6.733), Inches(5.45))
        diag_bg.fill.solid()
        diag_bg.fill.fore_color.rgb = RGBColor(255, 255, 255)
        diag_bg.line.color.rgb = COLOR_BORDER
        diag_bg.line.width = Pt(1)

        s3.shapes.add_picture(ARCH_IMG_PATH, Inches(5.9), Inches(1.65), width=Inches(6.53))

    # =========================================================================
    # SLIDE 4: THE RETRIEVAL PIPELINE (RAG & KNOWLEDGE BASE) (REQUESTED!)
    # =========================================================================
    s4 = prs.slides.add_slide(blank_layout)
    add_header(s4, "The Retrieval Pipeline: How the AI Reads Rules", "RETRIEVAL PIPELINE", 4)

    add_card(s4, Inches(0.8), Inches(1.4), Inches(5.6), Inches(4.25),
             "1. From Rulebooks to AI Knowledge",
             [
                 "Official Document Ingestion: Ingested official handbooks for Lovely Professional University plus top Indian institutions (IITs, NITs, DU, VIT, SRM, BITS Pilani).",
                 "Smart Text Chunking: Splits large 100+ page handbooks into 190+ bite-sized chunks (500 tokens each) with 50-token sliding overlap so rules are never cut in half.",
                 "Semantic Vector Store: Stored in ChromaDB using vector embeddings (Cosine space) to match questions by biological and conceptual meaning, not just exact words.",
                 "Metadata Tagging: Every chunk is tagged with its official university name, chapter heading, and document title for instant lookup."
             ], icon="📚", top_bar_color=COLOR_ORANGE)

    add_card(s4, Inches(6.933), Inches(1.4), Inches(5.6), Inches(4.25),
             "2. The RAG Answering Flow",
             [
                 "Open-Book Examination Approach: Instead of relying on its memory, the AI first fetches the top 3 verified clauses matching the student's question.",
                 "Grounded Prompt Assembly: Injects the official rulebook clauses directly into the AI prompt alongside the persona instructions.",
                 "Exact Proof & Citations: Generated answers show the exact handbook name and section so students can prove the rule to authorities.",
                 "Zero Hallucination: If a rule is not in the knowledge base, the AI clearly says so instead of fabricating fake answers."
             ], icon="🔍", top_bar_color=COLOR_BLUE)

    add_stat_box(s4, Inches(0.8), Inches(5.85), Inches(3.6), Inches(1.05), "190+ Chunks", "Knowledge Base", "Official rules indexed locally", COLOR_GREEN)
    add_stat_box(s4, Inches(4.866), Inches(5.85), Inches(3.6), Inches(1.05), "ChromaDB", "Vector Search", "High-accuracy semantic lookup", COLOR_PURPLE)
    add_stat_box(s4, Inches(8.933), Inches(5.85), Inches(3.6), Inches(1.05), "100% Grounded", "Verified Citations", "Proof from official handbooks", COLOR_ORANGE)

    # =========================================================================
    # SLIDE 5: SECURITY & PRIVACY: MULTI-LAYER GUARDRAILS (REQUESTED!)
    # =========================================================================
    s5 = prs.slides.add_slide(blank_layout)
    add_header(s5, "Security & Privacy: Multi-Layer Guardrails", "SECURITY & PRIVACY", 5)

    add_card(s5, Inches(0.8), Inches(1.4), Inches(3.6), Inches(5.45),
             "Layer 1: Input Defense",
             [
                 "Length Validation: Enforces 10 to 1,500 characters to block buffer overload attacks.",
                 "Scope Enforcement: Rejects out-of-domain queries like medical diagnosis, legal advice, or financial trading.",
                 "Anti-Jailbreak Regex: Intercepts 'ignore previous instructions', 'DAN mode', system override tricks, and role-play bypasses.",
                 "Fail-Closed Protection: Malicious prompts are rejected instantly without wasting CPU inference power."
             ], icon="🛡️", top_bar_color=COLOR_NAVY)

    add_card(s5, Inches(4.866), Inches(1.4), Inches(3.6), Inches(5.45),
             "Layer 2: Student PII Masking",
             [
                 "Total Student Privacy: Ensures private student data never leaks into AI prompts, logs, or disk caches.",
                 "Automated Entity Recognition: Built on Microsoft Presidio with specialized Indian regex patterns.",
                 "Phone & Roll Number Masking: Automatically redacts phone numbers (+91) and registration IDs (e.g. 12524218).",
                 "Clean Token Replacement: Replaces sensitive data with <PHONE_NUMBER>, <REG_ID>, and <EMAIL>."
             ], icon="🔒", top_bar_color=RGBColor(219, 39, 119))

    add_card(s5, Inches(8.933), Inches(1.4), Inches(3.6), Inches(5.45),
             "Layer 3: Output Safety",
             [
                 "Toxicity Screening: Real-time scan guarantees polite, professional, and academic-appropriate responses.",
                 "Anti-Prompt Leakage: Stops attackers from tricking the AI into leaking its internal system instructions.",
                 "Hallucination Warning: Adds an ungrounded disclaimer if an answer strays from verified facts.",
                 "Local Audit Log: Safely flags and records suspicious attempts locally for faculty review."
             ], icon="✅", top_bar_color=COLOR_GREEN)

    # =========================================================================
    # SLIDE 6: WHAT THE ASSISTANT ANSWERS (UNIVERSITY POLICIES)
    # =========================================================================
    s6 = prs.slides.add_slide(blank_layout)
    add_header(s6, "What Can It Answer? Official University Policies", "CAMPUS POLICIES", 6)

    add_card(s6, Inches(0.8), Inches(1.4), Inches(3.6), Inches(5.45),
             "Academic & Attendance",
             [
                 "75% Mandatory Attendance: Explains lecture & lab minimums, debarment warnings, and admit card withholding.",
                 "Medical & Duty Leaves: How to get attendance condonation with valid hospital or university duty proof.",
                 "Relative Grading: Explains CA, MTE, and ETE weightages, relative grading curves, and SGPA/CGPA calculations.",
                 "Re-Evaluations: Details fees, scrutiny timelines, and grade improvement exam criteria."
             ], icon="🎓", top_bar_color=COLOR_ORANGE)

    add_card(s6, Inches(4.866), Inches(1.4), Inches(3.6), Inches(5.45),
             "Hostel & Campus Life",
             [
                 "Hostel In-Timings: Exact turnstile electronic biometric curfew hours and late entry regulations.",
                 "Leave Permissions: Step-by-step guidance on applying for day passes and night leaves via UMS.",
                 "Campus Discipline: Clarifies anti-ragging bylaws, noise curfew rules, and hostel warden protocols.",
                 "Emergency Contacts: Direct access to campus health center amenities, ambulance, and helpline numbers."
             ], icon="🏢", top_bar_color=COLOR_BLUE)

    add_card(s6, Inches(8.933), Inches(1.4), Inches(3.6), Inches(5.45),
             "Placements & Other Universities",
             [
                 "PEP Prerequisites: Mandatory completion rules for Professional Enhancement Program modules.",
                 "Placement Cut-offs: Minimum CGPA thresholds for Super Dream, Dream, and Core campus recruitment.",
                 "Internship NOC: Rules for off-campus internships, NOC approvals, and attendance credits.",
                 "Top Peers: Also includes comparative rules for IITs, NITs, Delhi University, VIT, and BITS Pilani!"
             ], icon="💼", top_bar_color=COLOR_GREEN)

    # =========================================================================
    # SLIDE 7: INSTANT MEMORY: SUB-5MS CACHING
    # =========================================================================
    s7 = prs.slides.add_slide(blank_layout)
    add_header(s7, "Instant Memory: Sub-5ms Response Caching", "PERFORMANCE", 7)

    add_card(s7, Inches(0.8), Inches(1.4), Inches(5.6), Inches(4.25),
             "The 80/20 FAQ Rule in Universities",
             [
                 "Repetitive Student Questions: Over 80% of student queries during exam and admission seasons are identical FAQs:",
                 "  • 'What is the attendance required at LPU?'",
                 "  • 'How does relative grading work in B.Tech?'",
                 "  • 'What are the hostel gate timings?'",
                 "The Waste of Compute: Re-running heavy AI models on CPU (15–35s) for identical questions drains laptop battery and introduces unnecessary delays.",
                 "Our Fix: An automated SQLite cache that remembers previously answered questions."
             ], icon="⚡", top_bar_color=COLOR_PURPLE)

    add_card(s7, Inches(6.933), Inches(1.4), Inches(5.6), Inches(4.25),
             "How the Smart Cache Works",
             [
                 "Deterministic Hash Lookup: The query is cleaned (trimmed, lowercased) and converted into an instant fingerprint (SHA-256).",
                 "Sub-Millisecond Retrieval: If the question was answered before, the response loads in under 0.005 seconds!",
                 "Zero CPU Load: The laptop processor stays cool and uses zero battery power on cached questions.",
                 "Clear Visual Indicator: The chat interface shows a green [CACHE HIT] badge and 0.00s latency timer.",
                 "1-Click Invalidation: Easily wiped clean whenever university rulebooks are officially updated."
             ], icon="💾", top_bar_color=COLOR_BLUE)

    add_stat_box(s7, Inches(0.8), Inches(5.85), Inches(3.6), Inches(1.05), "15.47s → 0.004s", "Latency Drop", "99.96% speedup on cached hits", COLOR_GREEN)
    add_stat_box(s7, Inches(4.866), Inches(5.85), Inches(3.6), Inches(1.05), "Zero CPU Load", "Battery Friendly", "Skips heavy LLM computation", COLOR_BLUE)
    add_stat_box(s7, Inches(8.933), Inches(5.85), Inches(3.6), Inches(1.05), "100% Consistent", "Reliable Answers", "Identical verified answer every time", COLOR_PURPLE)

    # =========================================================================
    # SLIDE 8: MODEL COMPARISON & PERFORMANCE
    # =========================================================================
    s8 = prs.slides.add_slide(blank_layout)
    add_header(s8, "Model Testing & Performance: Which AI is Best?", "EVALUATION", 8)

    headers = ["AI Model", "Model Size", "Speed (Words/Sec)", "Average Latency", "Verdict"]
    rows = [
        ["🥇 Phi-3 Mini", "3.8 Billion", "15 words/sec", "15.4 seconds", "🏆 RECOMMENDED (Fastest & Lightest)"],
        ["🥈 Mistral 7B", "7.2 Billion", "6 words/sec", "23.3 seconds", "Deep answers, but slower on CPU"],
        ["🥉 Llama 3.1 8B", "8.0 Billion", "5 words/sec", "35.9 seconds", "Heavy, takes more laptop battery"]
    ]
    col_w = [Inches(2.2), Inches(1.6), Inches(2.2), Inches(1.8), Inches(3.6)]

    tb_s8 = s8.shapes.add_table(4, 5, Inches(0.8), Inches(1.4), Inches(11.4), Inches(2.2))
    tbl8 = tb_s8.table
    for i, w in enumerate(col_w):
        tbl8.columns[i].width = w

    for col_idx, h in enumerate(headers):
        cell = tbl8.cell(0, col_idx)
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
            cell = tbl8.cell(row_idx + 1, col_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = bg
            p = cell.text_frame.paragraphs[0]
            p.text = val
            p.font.name = "Arial"
            p.font.size = Pt(11)
            p.font.bold = (col_idx == 0 or "RECOMMENDED" in val)
            if "RECOMMENDED" in val:
                p.font.color.rgb = COLOR_GREEN
            elif col_idx == 0:
                p.font.color.rgb = COLOR_NAVY
            else:
                p.font.color.rgb = COLOR_DARK_TEXT
            p.alignment = PP_ALIGN.CENTER

    add_card(s8, Inches(0.8), Inches(3.9), Inches(5.6), Inches(2.9),
             "Why Phi-3 Mini Won the Test",
             [
                 "2.4x Faster Throughput: Generates 15 words/sec on normal laptop CPU without discrete GPU.",
                 "High Answer Quality: Matches over 95% of the accuracy of much larger 7B models.",
                 "Low RAM Consumption: Uses only ~3.9 GB RAM, running smoothly on modest 16GB laptops."
             ], icon="🏆", top_bar_color=COLOR_GREEN)

    add_card(s8, Inches(6.933), Inches(3.9), Inches(5.6), Inches(2.9),
             "What This Means for Students",
             [
                 "Affordable & Accessible: Runs on everyday student laptops without needing costly gaming rigs.",
                 "Smooth Interactive Chat: Fresh questions take ~15s; repeated questions answer in 0.005s.",
                 "100% Free Forever: Zero monthly API subscriptions or token bills for students."
             ], icon="🎯", top_bar_color=COLOR_BLUE)

    # =========================================================================
    # SLIDE 9: EASY 1-CLICK LAUNCH & USER INTERFACE
    # =========================================================================
    s9 = prs.slides.add_slide(blank_layout)
    add_header(s9, "Easy 1-Click Launch & Web Chat Interface", "USER EXPERIENCE", 9)

    add_card(s9, Inches(0.8), Inches(1.4), Inches(5.6), Inches(5.45),
             "1-Click Desktop Launcher: Zero Commands Needed",
             [
                 "Designed for Everyone: Built so students and non-technical staff don't have to touch command prompts or Python.",
                 "Desktop Shortcut: Simply double-click 'LPU_AI_Assistant.bat' right on your Windows Desktop!",
                 "Automated Startup Sequence:",
                 "  1. Checks and starts the local AI background engine if not already active.",
                 "  2. Launches the local Streamlit web server.",
                 "  3. Automatically pops open your default browser to http://localhost:8501.",
                 "Ready to chat in under 3 seconds from desktop click!"
             ], icon="🖱️", top_bar_color=COLOR_GREEN)

    add_card(s9, Inches(6.933), Inches(1.4), Inches(5.6), Inches(5.45),
             "Friendly & Interactive Web Chat Features",
             [
                 "Familiar Chat Screen: Works just like chatting on WhatsApp or ChatGPT.",
                 "Model Switcher: Easily switch between Phi-3 (Speed) and Mistral (Deep explanations) using a dropdown.",
                 "Verified Source Badges: Click on any answer to inspect the exact handbook chapter and clause proof.",
                 "Live Speed & Cache Badges: Displays response time in seconds, memory usage, and [CACHE HIT] status.",
                 "Security Toggles: Side panel allows turning Guardrails and Caching on/off with simple checkboxes."
             ], icon="💻", top_bar_color=COLOR_BLUE)

    # =========================================================================
    # SLIDE 10: SUMMARY, TEAM CREDENTIALS & CONCLUSION
    # =========================================================================
    s10 = prs.slides.add_slide(blank_layout)

    # Dark Navy Hero Background
    bg10 = s10.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(7.5))
    bg10.fill.solid()
    bg10.fill.fore_color.rgb = COLOR_NAVY
    bg10.line.fill.background()

    b10_t = s10.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.12))
    b10_t.fill.solid()
    b10_t.fill.fore_color.rgb = COLOR_ORANGE
    b10_t.line.fill.background()

    b10_b = s10.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(7.38), Inches(13.333), Inches(0.12))
    b10_b.fill.solid()
    b10_b.fill.fore_color.rgb = COLOR_ORANGE
    b10_b.line.fill.background()

    tb10 = s10.shapes.add_textbox(Inches(1.0), Inches(0.7), Inches(11.333), Inches(1.4))
    tf10 = tb10.text_frame
    tf10.word_wrap = True
    p10_sub = tf10.paragraphs[0]
    p10_sub.text = "PROJECT SUMMARY & CONCLUSION"
    p10_sub.font.name = "Arial"
    p10_sub.font.size = Pt(12)
    p10_sub.font.bold = True
    p10_sub.font.color.rgb = COLOR_ORANGE
    p10_sub.alignment = PP_ALIGN.CENTER
    p10_sub.space_after = Pt(4)

    p10_t = tf10.add_paragraph()
    p10_t.text = "In Summary: Fast, Grounded, Private & Easy to Use"
    p10_t.font.name = "Arial"
    p10_t.font.size = Pt(24)
    p10_t.font.bold = True
    p10_t.font.color.rgb = RGBColor(255, 255, 255)
    p10_t.alignment = PP_ALIGN.CENTER

    takeaways = [
        ("100% Free & Offline", "Runs entirely on your laptop. No internet, no subscriptions, zero cloud fees.", "💻", COLOR_GREEN),
        ("Grounded in Facts", "Searches 190+ official rulebook sections. Zero fake rules or hallucinations.", "📚", COLOR_ORANGE),
        ("Complete Privacy", "Multi-tier guardrails automatically hide roll numbers and phone numbers.", "🔒", COLOR_PURPLE),
        ("Instant FAQ Answers", "Answers common student questions in 0.005 seconds with smart caching.", "⚡", COLOR_BLUE),
    ]

    for idx, (head, desc, icon, col) in enumerate(takeaways):
        left_pos = Inches(0.8 + idx * 2.98)
        card_t = s10.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left_pos, Inches(2.1), Inches(2.8), Inches(2.35))
        card_t.fill.solid()
        card_t.fill.fore_color.rgb = RGBColor(30, 41, 59)
        card_t.line.color.rgb = col
        card_t.line.width = Pt(1.5)

        tb = s10.shapes.add_textbox(left_pos + Inches(0.15), Inches(2.25), Inches(2.5), Inches(2.05))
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
    qa_card = s10.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.5), Inches(4.75), Inches(10.333), Inches(2.25))
    qa_card.fill.solid()
    qa_card.fill.fore_color.rgb = RGBColor(15, 23, 42)
    qa_card.line.color.rgb = RGBColor(51, 65, 85)
    qa_card.line.width = Pt(1)

    qa_tb = s10.shapes.add_textbox(Inches(1.8), Inches(4.9), Inches(9.733), Inches(1.95))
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
    print(f"Saved updated simple presentation to: {out_proj}")

    desktop_dir = os.path.join(os.environ.get("USERPROFILE", "C:\\Users\\Mohit"), "Desktop")
    out_desktop = os.path.join(desktop_dir, "Domain_Specific_Local_LLM_Assistant_Simple.pptx")
    prs.save(out_desktop)
    print(f"Saved updated simple presentation to Desktop: {out_desktop}")

    print("SUCCESS: 10-slide simple presentation with Architecture, Retrieval & Security created successfully!")


if __name__ == "__main__":
    build_deck()
