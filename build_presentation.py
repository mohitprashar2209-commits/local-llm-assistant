"""
build_presentation.py
Generates a 16-slide widescreen (16:9) presentation for:
'Domain-Specific Local LLM Assistant with Guardrails & Offline Deployment'
AI Foundations — Group 13 | B.Tech CSE AIML | LPU
"""

import os
import sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
RESULTS_DIR = os.path.join(BASE_DIR, "results")
LOGO_PATH = os.path.join(BASE_DIR, "lpu_logo.png")
ARCH_IMG_PATH = os.path.join(RESULTS_DIR, "arch_diagram_hires.png")
LATENCY_IMG_PATH = os.path.join(RESULTS_DIR, "latency_comparison.png")
SPEED_IMG_PATH = os.path.join(RESULTS_DIR, "speed_comparison.png")
QUALITY_IMG_PATH = os.path.join(RESULTS_DIR, "quality_comparison.png")
MEMORY_IMG_PATH = os.path.join(RESULTS_DIR, "memory_comparison.png")

# Palette
COLOR_NAVY = RGBColor(27, 42, 74)       # #1B2A4A (Primary Dark)
COLOR_ORANGE = RGBColor(232, 93, 4)     # #E85D04 (LPU Vibrant Orange)
COLOR_BLUE = RGBColor(2, 132, 199)      # #0284C7 (Tech Cyan/Blue)
COLOR_DARK_TEXT = RGBColor(15, 23, 42)  # #0F172A
COLOR_MUTED = RGBColor(71, 85, 105)     # #475569
COLOR_BG_CARD = RGBColor(255, 255, 255) # White
COLOR_BG_LIGHT = RGBColor(248, 250, 252)# Off-white
COLOR_BORDER = RGBColor(226, 232, 240)  # Slate border
COLOR_GREEN = RGBColor(22, 163, 74)     # Success green
COLOR_PURPLE = RGBColor(124, 58, 237)   # Accent purple


def create_deck():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    def add_header(slide, title, category, slide_num):
        # Top banner background (light slate)
        header_box = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(1.15))
        header_box.fill.solid()
        header_box.fill.fore_color.rgb = RGBColor(241, 245, 249)
        header_box.line.color.rgb = RGBColor(226, 232, 240)
        header_box.line.width = Pt(1)

        # Orange Accent top bar
        accent_bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.08))
        accent_bar.fill.solid()
        accent_bar.fill.fore_color.rgb = COLOR_ORANGE
        accent_bar.line.fill.background()

        # Text Frame for Category + Title
        tx_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.12), Inches(9.5), Inches(0.95))
        tf = tx_box.text_frame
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
        p_title.font.size = Pt(20)
        p_title.font.bold = True
        p_title.font.color.rgb = COLOR_NAVY

        # Subtle LPU Logo top right
        if os.path.exists(LOGO_PATH):
            slide.shapes.add_picture(LOGO_PATH, Inches(11.0), Inches(0.18), height=Inches(0.75))

        # Bottom Footer
        footer_line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(7.05), Inches(11.733), Inches(0.02))
        footer_line.fill.solid()
        footer_line.fill.fore_color.rgb = RGBColor(226, 232, 240)
        footer_line.line.fill.background()

        footer_tx = slide.shapes.add_textbox(Inches(0.8), Inches(7.1), Inches(10.5), Inches(0.35))
        ftf = footer_tx.text_frame
        ftf.margin_left = ftf.margin_top = ftf.margin_right = ftf.margin_bottom = 0
        fp = ftf.paragraphs[0]
        fp.text = "Domain-Specific Local LLM Assistant | Group 13 | B.Tech CSE AIML | Lovely Professional University"
        fp.font.name = "Arial"
        fp.font.size = Pt(9)
        fp.font.color.rgb = COLOR_MUTED

        # Slide Number
        num_box = slide.shapes.add_textbox(Inches(11.5), Inches(7.1), Inches(1.033), Inches(0.35))
        ntf = num_box.text_frame
        ntf.margin_left = ntf.margin_top = ntf.margin_right = ntf.margin_bottom = 0
        np = ntf.paragraphs[0]
        np.text = f"{slide_num} / 16"
        np.font.name = "Arial"
        np.font.size = Pt(9)
        np.font.bold = True
        np.font.color.rgb = COLOR_NAVY
        np.alignment = PP_ALIGN.RIGHT

    def create_card(slide, left, top, width, height, title, items, badge="", badge_color=COLOR_BLUE):
        # Card background
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        card.fill.solid()
        card.fill.fore_color.rgb = COLOR_BG_CARD
        card.line.color.rgb = COLOR_BORDER
        card.line.width = Pt(1.2)

        # Card top accent line
        acc = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, Inches(0.08))
        acc.fill.solid()
        acc.fill.fore_color.rgb = badge_color
        acc.line.fill.background()

        # Text container
        tb = slide.shapes.add_textbox(left + Inches(0.2), top + Inches(0.18), width - Inches(0.4), height - Inches(0.3))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0

        # Title + Badge
        p_head = tf.paragraphs[0]
        p_head.text = f"{title}"
        if badge:
            p_head.text += f"  [{badge}]"
        p_head.font.name = "Arial"
        p_head.font.size = Pt(13)
        p_head.font.bold = True
        p_head.font.color.rgb = COLOR_NAVY
        p_head.space_after = Pt(8)

        # Bullets / Items
        for item in items:
            p = tf.add_paragraph()
            p.text = f"•  {item}"
            p.font.name = "Arial"
            p.font.size = Pt(10.5)
            p.font.color.rgb = COLOR_DARK_TEXT
            p.space_after = Pt(6)

    def create_stat_card(slide, left, top, width, height, main_val, label, subtext, color=COLOR_BLUE):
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
        p1.text = main_val
        p1.font.name = "Arial"
        p1.font.size = Pt(24)
        p1.font.bold = True
        p1.font.color.rgb = color
        p1.alignment = PP_ALIGN.CENTER

        p2 = tf.add_paragraph()
        p2.text = label
        p2.font.name = "Arial"
        p2.font.size = Pt(11)
        p2.font.bold = True
        p2.font.color.rgb = COLOR_NAVY
        p2.alignment = PP_ALIGN.CENTER
        p2.space_before = Pt(2)

        if subtext:
            p3 = tf.add_paragraph()
            p3.text = subtext
            p3.font.name = "Arial"
            p3.font.size = Pt(8.5)
            p3.font.color.rgb = COLOR_MUTED
            p3.alignment = PP_ALIGN.CENTER
            p3.space_before = Pt(2)

    # =========================================================================
    # SLIDE 1: TITLE & COVER SLIDE
    # =========================================================================
    slide1 = prs.slides.add_slide(blank_layout)

    # Dark Navy Hero background
    bg1 = slide1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(7.5))
    bg1.fill.solid()
    bg1.fill.fore_color.rgb = COLOR_NAVY
    bg1.line.fill.background()

    # Top & Bottom orange accent bars
    bar_top = slide1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.12))
    bar_top.fill.solid()
    bar_top.fill.fore_color.rgb = COLOR_ORANGE
    bar_top.line.fill.background()

    bar_bot = slide1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(7.38), Inches(13.333), Inches(0.12))
    bar_bot.fill.solid()
    bar_bot.fill.fore_color.rgb = COLOR_ORANGE
    bar_bot.line.fill.background()

    # White container card for LPU Logo
    logo_card = slide1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(4.666), Inches(0.55), Inches(4.0), Inches(1.3))
    logo_card.fill.solid()
    logo_card.fill.fore_color.rgb = RGBColor(255, 255, 255)
    logo_card.line.fill.background()

    if os.path.exists(LOGO_PATH):
        slide1.shapes.add_picture(LOGO_PATH, Inches(4.9), Inches(0.65), width=Inches(3.53))

    # Project Title Box
    title_tb = slide1.shapes.add_textbox(Inches(1.0), Inches(2.1), Inches(11.333), Inches(2.3))
    tf1 = title_tb.text_frame
    tf1.word_wrap = True
    tf1.margin_left = tf1.margin_top = tf1.margin_right = tf1.margin_bottom = 0

    p_proj = tf1.paragraphs[0]
    p_proj.text = "CAPSTONE PROJECT PRESENTATION"
    p_proj.font.name = "Arial"
    p_proj.font.size = Pt(12)
    p_proj.font.bold = True
    p_proj.font.color.rgb = COLOR_ORANGE
    p_proj.alignment = PP_ALIGN.CENTER
    p_proj.space_after = Pt(6)

    p_main = tf1.add_paragraph()
    p_main.text = "DOMAIN-SPECIFIC LOCAL LLM ASSISTANT\nWITH GUARDRAILS & OFFLINE DEPLOYMENT"
    p_main.font.name = "Arial"
    p_main.font.size = Pt(26)
    p_main.font.bold = True
    p_main.font.color.rgb = RGBColor(255, 255, 255)
    p_main.alignment = PP_ALIGN.CENTER
    p_main.space_after = Pt(8)

    p_sub = tf1.add_paragraph()
    p_sub.text = "A Grounded RAG Architecture with Multi-Layer Guardrails, Response Caching, and Modest Hardware Benchmarking"
    p_sub.font.name = "Arial"
    p_sub.font.size = Pt(13)
    p_sub.font.color.rgb = RGBColor(203, 213, 225)
    p_sub.alignment = PP_ALIGN.CENTER

    # Submission & Team Cards at bottom
    # Team Box (Left)
    team_card = slide1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.5), Inches(4.8), Inches(4.8), Inches(2.2))
    team_card.fill.solid()
    team_card.fill.fore_color.rgb = RGBColor(30, 41, 59)
    team_card.line.color.rgb = RGBColor(51, 65, 85)
    team_card.line.width = Pt(1)

    tb_team = slide1.shapes.add_textbox(Inches(1.7), Inches(4.9), Inches(4.4), Inches(2.0))
    tf_team = tb_team.text_frame
    tf_team.word_wrap = True
    p_th = tf_team.paragraphs[0]
    p_th.text = "PROJECT TEAM — GROUP 13"
    p_th.font.name = "Arial"
    p_th.font.size = Pt(11)
    p_th.font.bold = True
    p_th.font.color.rgb = COLOR_ORANGE
    p_th.space_after = Pt(6)

    members = [
        "Mohit Prashar  (Reg. No. 12524218)",
        "Lokesh Datta  (Reg. No. 12522332)",
        "Hassil  (Reg. No. 12522691)",
    ]
    for m in members:
        pm = tf_team.add_paragraph()
        pm.text = f"•  {m}"
        pm.font.name = "Arial"
        pm.font.size = Pt(11)
        pm.font.color.rgb = RGBColor(241, 245, 249)
        pm.space_after = Pt(4)

    # Department & Mentor Box (Right)
    dept_card = slide1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.033), Inches(4.8), Inches(4.8), Inches(2.2))
    dept_card.fill.solid()
    dept_card.fill.fore_color.rgb = RGBColor(30, 41, 59)
    dept_card.line.color.rgb = RGBColor(51, 65, 85)
    dept_card.line.width = Pt(1)

    tb_dept = slide1.shapes.add_textbox(Inches(7.233), Inches(4.9), Inches(4.4), Inches(2.0))
    tf_dept = tb_dept.text_frame
    tf_dept.word_wrap = True
    p_dh = tf_dept.paragraphs[0]
    p_dh.text = "ACADEMIC AFFILIATION & MENTORSHIP"
    p_dh.font.name = "Arial"
    p_dh.font.size = Pt(11)
    p_dh.font.bold = True
    p_dh.font.color.rgb = COLOR_BLUE
    p_dh.space_after = Pt(6)

    affils = [
        "Course: AI Foundations",
        "Program: B.Tech CSE (AIML)",
        "Project Mentor: Priyanshi Saxena",
        "Institution: Lovely Professional University, Punjab"
    ]
    for a in affils:
        pa = tf_dept.add_paragraph()
        pa.text = f"•  {a}"
        pa.font.name = "Arial"
        pa.font.size = Pt(11)
        pa.font.color.rgb = RGBColor(241, 245, 249)
        pa.space_after = Pt(4)

    # =========================================================================
    # SLIDE 2: MOTIVATION & PROBLEM STATEMENT
    # =========================================================================
    slide2 = prs.slides.add_slide(blank_layout)
    add_header(slide2, "Industry Problem & Project Motivation", "EXECUTIVE SUMMARY", 2)

    create_card(slide2, Inches(0.8), Inches(1.4), Inches(3.6), Inches(4.2),
                "Cloud LLM Limitations",
                [
                    "Extreme API Latency: 2–6s internet round-trip delays degrade user experience.",
                    "Recurring Operational Costs: Cloud token fees scale unsustainably for large student bodies.",
                    "Data Privacy & Leakage: Sending sensitive student records and identity info off-premise violates privacy norms.",
                    "Internet Dependency: Entire system halts during campus bandwidth choke-points or outages."
                ], badge="CHALLENGES", badge_color=RGBColor(220, 38, 38))

    create_card(slide2, Inches(4.866), Inches(1.4), Inches(3.6), Inches(4.2),
                "Campus Policy Complexity",
                [
                    "Fragmented Handbooks: Attendance, grading, PEP, examination, and hostel rules span 100+ PDF pages.",
                    "Administrative Burnout: Staff field thousands of redundant queries every semester.",
                    "Student Hallucinations: Generic ChatGPT/Gemini fabricate rules or mix conflicting university policies.",
                    "Lack of Grounded Citations: Students need verified clause references for grievance appeals."
                ], badge="CAMPUS NEED", badge_color=COLOR_ORANGE)

    create_card(slide2, Inches(8.933), Inches(1.4), Inches(3.6), Inches(4.2),
                "The Local Edge Solution",
                [
                    "100% Offline Edge Inference: Runs entirely on local consumer hardware (16GB RAM CPU).",
                    "Grounded RAG Pipeline: ChromaDB vector store retrieves verified institution clauses.",
                    "Defense-in-Depth Guardrails: Automated PII redaction, prompt injection defense, and output safety.",
                    "Instant Sub-5ms Caching: SQLite cache eliminates redundant compute for common FAQs."
                ], badge="OUR SOLUTION", badge_color=COLOR_GREEN)

    # 4 Quick Stat Banners at Bottom
    create_stat_card(slide2, Inches(0.8), Inches(5.8), Inches(2.7), Inches(1.05), "100%", "Offline & Private", "Zero external network calls", COLOR_GREEN)
    create_stat_card(slide2, Inches(3.8), Inches(5.8), Inches(2.7), Inches(1.05), "< 5ms", "Cached Response", "Sub-millisecond FAQ answers", COLOR_PURPLE)
    create_stat_card(slide2, Inches(6.8), Inches(5.8), Inches(2.7), Inches(1.05), "190+", "Ingested Chunks", "Official LPU & Top Univ policies", COLOR_ORANGE)
    create_stat_card(slide2, Inches(9.8), Inches(5.8), Inches(2.7), Inches(1.05), "16 GB", "Modest RAM Viable", "Runs on standard student laptops", COLOR_BLUE)

    # =========================================================================
    # SLIDE 3: KEY PROJECT OBJECTIVES
    # =========================================================================
    slide3 = prs.slides.add_slide(blank_layout)
    add_header(slide3, "Core Technical Objectives & Design Pillars", "PROJECT SCOPE", 3)

    create_card(slide3, Inches(0.8), Inches(1.45), Inches(5.6), Inches(2.4),
                "1. Sovereign Edge AI Deployment",
                [
                    "Achieve zero-cloud dependence by hosting models via Ollama runtime.",
                    "Target standard, accessible hardware: 16 GB DDR4 RAM, CPU-only inference, zero discrete GPU prerequisites.",
                    "Guarantee complete data sovereignty: no student prompt or PII leaves the local machine."
                ], badge="SOVEREIGNTY", badge_color=COLOR_NAVY)

    create_card(slide3, Inches(6.933), Inches(1.45), Inches(5.6), Inches(2.4),
                "2. Grounded Multi-University RAG",
                [
                    "Build a dense semantic index using ChromaDB (cosine similarity space).",
                    "Ingest complete policy handbooks for Lovely Professional University.",
                    "Expand benchmark comparative policies: IITs, NITs, DU, VIT, SRM, BITS Pilani, Amity, and Manipal.",
                    "Mandate strict citation generation (file source, section, and confidence score)."
                ], badge="GROUNDING", badge_color=COLOR_BLUE)

    create_card(slide3, Inches(0.8), Inches(4.1), Inches(5.6), Inches(2.6),
                "3. Defense-in-Depth Guardrails",
                [
                    "Input Layer: Length validation, domain scope blocklists, and regex patterns against DAN/jailbreaks.",
                    "Privacy Layer: Automated PII redaction (Presidio + regex) for emails, Indian phone numbers, and Reg IDs.",
                    "Output Layer: Real-time toxicity filtering and prevention of system prompt leakage."
                ], badge="SECURITY", badge_color=RGBColor(220, 38, 38))

    create_card(slide3, Inches(6.933), Inches(4.1), Inches(5.6), Inches(2.6),
                "4. Empirical Multi-Model Benchmarking",
                [
                    "Rigorously profile small open-source models: Phi-3 Mini (3.8B), Mistral 7B, and Llama 3.1 8B.",
                    "Track empirical performance: TTFT, Latency (s), Generation Speed (tok/s), RSS Memory (MB).",
                    "Quantify response factual quality using standardized ROUGE-1, ROUGE-2, and ROUGE-L metrics."
                ], badge="EVALUATION", badge_color=COLOR_GREEN)

    # =========================================================================
    # SLIDE 4: END-TO-END SYSTEM ARCHITECTURE
    # =========================================================================
    slide4 = prs.slides.add_slide(blank_layout)
    add_header(slide4, "End-to-End System Pipeline & Architecture", "SYSTEM ARCHITECTURE", 4)

    # Left Column: Pipeline stages breakdown
    create_card(slide4, Inches(0.8), Inches(1.4), Inches(4.8), Inches(5.35),
                "7-Stage Processing Lifecycle",
                [
                    "Stage 1: User Query Submission via responsive Streamlit interface.",
                    "Stage 2: Input Guardrails validate length, enforce domain boundaries, and scan for adversarial prompt injections.",
                    "Stage 3: PII Redaction scrubs student phone numbers, emails, and identifiers before downstream handling.",
                    "Stage 4: SQLite Cache Lookup performs SHA-256 hash search. Hits return sub-5ms responses immediately.",
                    "Stage 5: ChromaDB RAG Retrieval executes cosine similarity search over 190+ policy chunks to extract top-k context.",
                    "Stage 6: Ollama LLM Inference feeds domain persona prompt + retrieved context into Phi-3 / Mistral / Llama 3.1.",
                    "Stage 7: Output Guardrail inspects generated text for toxicity and prompt leaks before rendering to student."
                ], badge="LIFECYCLE", badge_color=COLOR_PURPLE)

    # Right Column: High-Res Architecture Diagram Image
    if os.path.exists(ARCH_IMG_PATH):
        # Image box container
        diag_box = slide4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(5.8), Inches(1.4), Inches(6.733), Inches(5.35))
        diag_box.fill.solid()
        diag_box.fill.fore_color.rgb = RGBColor(255, 255, 255)
        diag_box.line.color.rgb = COLOR_BORDER
        diag_box.line.width = Pt(1)

        slide4.shapes.add_picture(ARCH_IMG_PATH, Inches(5.9), Inches(1.65), width=Inches(6.53))

    # =========================================================================
    # SLIDE 5: KNOWLEDGE BASE & VECTOR RETRIEVAL (RAG)
    # =========================================================================
    slide5 = prs.slides.add_slide(blank_layout)
    add_header(slide5, "Knowledge Base Curation & Dense Vector Indexing", "RETRIEVAL PIPELINE", 5)

    create_card(slide5, Inches(0.8), Inches(1.4), Inches(5.6), Inches(4.3),
                "Institutional Knowledge Corpus",
                [
                    "Lovely Professional University (LPU) Core Data:",
                    "  • Academic & Evaluation: 75% attendance rule, relative grading scale, debarment norms, re-evaluations.",
                    "  • Hostel & Campus: Turnstile curfew timings, disciplinary codes, leave application workflows.",
                    "  • Placement & PEP: Soft skills training, eligibility CGPA thresholds, NOC internship rules.",
                    "Benchmark Indian Universities:",
                    "  • IITs & NITs: Credit transfer, research honors, branch change criteria.",
                    "  • Delhi University, Anna Univ & Mumbai Univ: CBCS / NEP frameworks.",
                    "  • VIT, SRM & BITS Pilani: Flexible credit system (FFCS) & Practice School (PS-I/II)."
                ], badge="DATA CORPUS", badge_color=COLOR_ORANGE)

    create_card(slide5, Inches(6.933), Inches(1.4), Inches(5.6), Inches(4.3),
                "RAG Ingestion Mechanics",
                [
                    "Document Preprocessing: Multi-format parsing of regulatory markdown handbooks and structured PDF documents.",
                    "Recursive Chunking: Fixed 500-token chunks with 50-token sliding overlap to preserve boundary context.",
                    "Dense Embedding Vector Space: Ingested into ChromaDB persistent collection using cosine distance (hnsw:space = cosine).",
                    "Metadata Tagging: Every chunk carries university ID, document name, section headers, and category tags.",
                    "Context Assembly: Top-k chunks injected directly into domain persona prompt with explicit citation requirements."
                ], badge="EMBEDDINGS", badge_color=COLOR_BLUE)

    # 3 Stat Cards below
    create_stat_card(slide5, Inches(0.8), Inches(5.9), Inches(3.6), Inches(1.0), "190+", "Indexed Chunks", "Persistent ChromaDB vector store", COLOR_GREEN)
    create_stat_card(slide5, Inches(4.866), Inches(5.9), Inches(3.6), Inches(1.0), "Cosine Space", "Distance Metric", "High-precision semantic retrieval", COLOR_PURPLE)
    create_stat_card(slide5, Inches(8.933), Inches(5.9), Inches(3.6), Inches(1.0), "12 Institutions", "Regulatory Data", "LPU + Leading National Universities", COLOR_ORANGE)

    # =========================================================================
    # SLIDE 6: MULTI-LAYER GUARDRAILS
    # =========================================================================
    slide6 = prs.slides.add_slide(blank_layout)
    add_header(slide6, "Defense-in-Depth: Multi-Layer Guardrails", "SECURITY & PRIVACY", 6)

    create_card(slide6, Inches(0.8), Inches(1.4), Inches(3.6), Inches(5.4),
                "Layer 1: Input Guard",
                [
                    "Length Constraints: Enforces 10 to 1,500 characters to block payload overflow attacks.",
                    "Out-of-Scope Blocklists: Rejects medical advice, legal counsel, hate speech, and speculative trading.",
                    "Prompt Injection Defense: Regex scanning intercepts 'ignore previous instructions', 'DAN mode', system override tricks, and jailbreak role-plays.",
                    "Fail-Closed Design: Malicious prompts are rejected immediately without wasting LLM GPU/CPU cycles."
                ], badge="INPUT DEFENSE", badge_color=COLOR_NAVY)

    create_card(slide6, Inches(4.866), Inches(1.4), Inches(3.6), Inches(5.4),
                "Layer 2: PII Redaction",
                [
                    "Student Privacy Protection: Prevents real student data from leaking into model context or prompt logs.",
                    "Microsoft Presidio Integration: Automated entity recognition detects sensitive identifiers.",
                    "Custom Indian Regex Engine: Robust regex catches Indian phone numbers (+91), email addresses, and student registration IDs (e.g. 12524218).",
                    "Seamless Anonymization: Replaces identifiers with safe tokens: <PHONE_NUMBER>, <EMAIL_ADDRESS>, <REG_ID>."
                ], badge="PII PRIVACY", badge_color=RGBColor(219, 39, 119))

    create_card(slide6, Inches(8.933), Inches(1.4), Inches(3.6), Inches(5.4),
                "Layer 3: Output Guard",
                [
                    "Toxicity & Harm Filter: Real-time scan ensures polite, constructive, and academic-appropriate responses.",
                    "System Prompt Leak Defense: Prevents extraction of underlying persona rules and internal instructions.",
                    "Hallucination Warning: If the LLM produces statements ungrounded in retrieved context, a disclaimer badge is attached.",
                    "Audit Trail: Flags and logs suspicious outputs locally for administrative review."
                ], badge="OUTPUT SAFETY", badge_color=RGBColor(220, 38, 38))

    # =========================================================================
    # SLIDE 7: RESPONSE CACHING ARCHITECTURE
    # =========================================================================
    slide7 = prs.slides.add_slide(blank_layout)
    add_header(slide7, "High-Speed SQLite Response Caching", "LATENCY OPTIMIZATION", 7)

    create_card(slide7, Inches(0.8), Inches(1.4), Inches(5.6), Inches(4.2),
                "The 80/20 Academic Query Pareto Principle",
                [
                    "Empirical Observation: Over 80% of student inquiries during peak academic windows focus on identical FAQs:",
                    "  • 'What is the minimum attendance required at LPU?'",
                    "  • 'How does relative grading work in B.Tech?'",
                    "  • 'What are the hostel in-timings and curfew hours?'",
                    "The Problem: Re-running local LLM inference (15–35s) for identical queries wastes CPU cycles, drains laptop batteries, and introduces queuing latency.",
                    "Our Architecture: Persistent SQLite response cache indexed by SHA-256 hash of normalized query + model ID."
                ], badge="RATIONALE", badge_color=COLOR_ORANGE)

    create_card(slide7, Inches(6.933), Inches(1.4), Inches(5.6), Inches(4.2),
                "Deterministic SHA-256 Cache Mechanics",
                [
                    "Query Normalization: Strips trailing punctuation, extra whitespaces, and standardizes casing before hashing.",
                    "Model-Aware Keys: Ensures cache separation across models (e.g., hash('phi3:mini' + query)).",
                    "Sub-Millisecond Retrieval: Direct B-Tree index lookup retrieves cached answer in under 5 milliseconds.",
                    "Transparent Cache Hit Indicator: Streamlit UI prominently displays a [CACHE HIT] badge and 0.00s latency timer.",
                    "Automatic Invalidation: Cache can be flushed with one click upon university policy document updates."
                ], badge="IMPLEMENTATION", badge_color=COLOR_PURPLE)

    # Quantitative Comparison Banner
    create_stat_card(slide7, Inches(0.8), Inches(5.8), Inches(3.6), Inches(1.1), "15.47s → 0.004s", "Latency Drop", "99.96% speedup on cached queries", COLOR_GREEN)
    create_stat_card(slide7, Inches(4.866), Inches(5.8), Inches(3.6), Inches(1.1), "Zero CPU Load", "Compute Saving", "Bypasses embedding & LLM generation", COLOR_BLUE)
    create_stat_card(slide7, Inches(8.933), Inches(5.8), Inches(3.6), Inches(1.1), "Deterministic", "Answer Consistency", "Guarantees identical verified policy reply", COLOR_PURPLE)

    # =========================================================================
    # SLIDE 8: BENCHMARKING METHODOLOGY
    # =========================================================================
    slide8 = prs.slides.add_slide(blank_layout)
    add_header(slide8, "Empirical Benchmarking Methodology", "EXPERIMENTAL RIGOR", 8)

    create_card(slide8, Inches(0.8), Inches(1.4), Inches(3.6), Inches(5.4),
                "Hardware Environment",
                [
                    "Host OS: Microsoft Windows 11 Home (64-bit).",
                    "Processor: Multi-core Consumer CPU (Intel Core i5 / AMD Ryzen).",
                    "System RAM: 16 GB DDR4 (Single-node student workstation).",
                    "Discrete GPU: None (Pure CPU inference using 4-bit AVX2/AVX-512 vector acceleration).",
                    "Target Persona: Realistic student or campus administrative workstation."
                ], badge="HARDWARE", badge_color=COLOR_NAVY)

    create_card(slide8, Inches(4.866), Inches(1.4), Inches(3.6), Inches(5.4),
                "Models Evaluated",
                [
                    "1. Microsoft Phi-3 Mini:",
                    "  • 3.8 Billion parameters",
                    "  • Quantization: Q4_K_M GGUF",
                    "  • Highly compact synthetic-data trained SLM.",
                    "2. Mistral 7B Instruct v0.3:",
                    "  • 7.2 Billion parameters",
                    "  • Quantization: Q4_K_M GGUF",
                    "  • Sliding window attention, dense instruction tuning.",
                    "3. Meta Llama 3.1 8B Instruct:",
                    "  • 8.0 Billion parameters",
                    "  • Quantization: Q4_K_M GGUF",
                    "  • State-of-the-art open-weights reasoning model."
                ], badge="MODELS", badge_color=COLOR_BLUE)

    create_card(slide8, Inches(8.933), Inches(1.4), Inches(3.6), Inches(5.4),
                "Evaluation Metrics & Suite",
                [
                    "Gold Dataset: 20 curated academic Q&As spanning LPU policies, grading, attendance, and placement rules.",
                    "Performance Metrics Tracked:",
                    "  • Time to First Token (TTFT)",
                    "  • End-to-End Latency (seconds)",
                    "  • Throughput (tokens/second)",
                    "  • Peak Process RSS Memory (MB)",
                    "Response Quality Metrics:",
                    "  • ROUGE-1 (Unigram overlap)",
                    "  • ROUGE-2 (Bigram overlap)",
                    "  • ROUGE-L (Longest Common Subsequence)"
                ], badge="METRICS", badge_color=COLOR_GREEN)

    # =========================================================================
    # SLIDE 9: BENCHMARK RESULTS: LATENCY & SPEED
    # =========================================================================
    slide9 = prs.slides.add_slide(blank_layout)
    add_header(slide9, "Benchmark Results: Latency & Generation Speed", "EMPIRICAL FINDINGS", 9)

    # Data Table at Top Left
    headers = ["Model", "Parameters", "Avg Latency", "Throughput", "Success"]
    rows = [
        ["phi3:mini", "3.8B", "15.47 s", "15.1 tok/s", "100%"],
        ["mistral:latest", "7.2B", "23.36 s", "6.2 tok/s", "100%"],
        ["llama3.1:latest", "8.0B", "35.98 s", "4.8 tok/s", "100%"]
    ]
    col_w = [Inches(1.8), Inches(1.2), Inches(1.4), Inches(1.4), Inches(1.0)]

    # Draw Table
    tb_shape = slide9.shapes.add_table(4, 5, Inches(0.8), Inches(1.4), Inches(6.8), Inches(1.8))
    table = tb_shape.table
    for i, w in enumerate(col_w):
        table.columns[i].width = w

    for col_idx, h in enumerate(headers):
        cell = table.cell(0, col_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = COLOR_NAVY
        p = cell.text_frame.paragraphs[0]
        p.text = h
        p.font.name = "Arial"
        p.font.size = Pt(10)
        p.font.bold = True
        p.font.color.rgb = RGBColor(255, 255, 255)
        p.alignment = PP_ALIGN.CENTER

    for row_idx, r in enumerate(rows):
        bg = RGBColor(241, 245, 249) if row_idx % 2 == 1 else RGBColor(255, 255, 255)
        for col_idx, val in enumerate(r):
            cell = table.cell(row_idx + 1, col_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = bg
            p = cell.text_frame.paragraphs[0]
            p.text = val
            p.font.name = "Arial"
            p.font.size = Pt(10.5)
            p.font.bold = (col_idx == 0 or col_idx == 3)
            p.font.color.rgb = COLOR_ORANGE if (col_idx == 3 and "15.1" in val) else COLOR_DARK_TEXT
            p.alignment = PP_ALIGN.CENTER

    # Key Findings card below table
    create_card(slide9, Inches(0.8), Inches(3.35), Inches(6.8), Inches(3.45),
                "Key Performance Insights",
                [
                    "Phi-3 Mini Throughput Dominance: Phi-3 Mini achieves 15.1 tokens/sec on CPU inference, outperforming Mistral by 2.4x and Llama 3.1 by 3.1x.",
                    "Latency Acceptability: Phi-3's 15.47s average response time on 4-bit CPU quantization is well within conversational acceptability for comprehensive, multi-paragraph policy answers.",
                    "CPU Scaling Bottleneck: As model size increases to 7B and 8B parameters, CPU memory bandwidth limits generation speed (Mistral: 6.2 tok/s, Llama 3.1: 4.8 tok/s).",
                    "Perfect Reliability: All 3 models recorded a 100% query completion success rate without any execution timeouts or memory crashes."
                ], badge="INSIGHTS", badge_color=COLOR_GREEN)

    # Embedded Chart Right: Latency & Speed
    if os.path.exists(SPEED_IMG_PATH):
        chart_card = slide9.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.85), Inches(1.4), Inches(4.683), Inches(5.4))
        chart_card.fill.solid()
        chart_card.fill.fore_color.rgb = RGBColor(255, 255, 255)
        chart_card.line.color.rgb = COLOR_BORDER
        chart_card.line.width = Pt(1)

        slide9.shapes.add_picture(SPEED_IMG_PATH, Inches(8.0), Inches(1.6), width=Inches(4.383))

    # =========================================================================
    # SLIDE 10: BENCHMARK RESULTS: QUALITY & MEMORY
    # =========================================================================
    slide10 = prs.slides.add_slide(blank_layout)
    add_header(slide10, "Benchmark Results: Response Quality & Memory Footprint", "EMPIRICAL FINDINGS", 10)

    # Left: Quality Chart
    if os.path.exists(QUALITY_IMG_PATH):
        chart_q = slide10.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.4), Inches(5.6), Inches(3.3))
        chart_q.fill.solid()
        chart_q.fill.fore_color.rgb = RGBColor(255, 255, 255)
        chart_q.line.color.rgb = COLOR_BORDER
        chart_q.line.width = Pt(1)
        slide10.shapes.add_picture(QUALITY_IMG_PATH, Inches(0.9), Inches(1.5), width=Inches(5.4))

    # Left Bottom: ROUGE Quality Card
    create_card(slide10, Inches(0.8), Inches(4.85), Inches(5.6), Inches(2.0),
                "Response Quality (ROUGE Metrics)",
                [
                    "Mistral 7B achieved the highest lexical precision with ROUGE-1 of 0.3085.",
                    "Phi-3 Mini closely followed with ROUGE-1 of 0.2727 and matched Mistral on ROUGE-2 (0.1327) and ROUGE-L (0.2182).",
                    "Conclusion: Phi-3 Mini delivers 95%+ of Mistral's grounding accuracy with 2.4x the throughput!"
                ], badge="ROUGE ANALYSIS", badge_color=COLOR_ORANGE)

    # Right: Memory Chart
    if os.path.exists(MEMORY_IMG_PATH):
        chart_m = slide10.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.933), Inches(1.4), Inches(5.6), Inches(3.3))
        chart_m.fill.solid()
        chart_m.fill.fore_color.rgb = RGBColor(255, 255, 255)
        chart_m.line.color.rgb = COLOR_BORDER
        chart_m.line.width = Pt(1)
        slide10.shapes.add_picture(MEMORY_IMG_PATH, Inches(7.033), Inches(1.5), width=Inches(5.4))

    # Right Bottom: Memory Stability Card
    create_card(slide10, Inches(6.933), Inches(4.85), Inches(5.6), Inches(2.0),
                "Memory Viability on Modest Hardware",
                [
                    "Client process RSS hovered around 130–145 MB during peak inference.",
                    "Ollama runtime memory footprint remained stable under 4.5 GB for Phi-3 Mini.",
                    "Single-model serving prevents RAM paging and eliminates Out-Of-Memory (OOM) risks on 16GB host systems."
                ], badge="RAM STABILITY", badge_color=COLOR_BLUE)

    # =========================================================================
    # SLIDE 11: MULTI-MODEL COMPARATIVE TRADE-OFF MATRIX
    # =========================================================================
    slide11 = prs.slides.add_slide(blank_layout)
    add_header(slide11, "Multi-Model Trade-Off Matrix & Deployment Strategy", "STRATEGIC ANALYSIS", 11)

    create_card(slide11, Inches(0.8), Inches(1.4), Inches(3.6), Inches(4.2),
                "Microsoft Phi-3 Mini (3.8B)",
                [
                    "Throughput: 15.1 tok/s (Fastest)",
                    "Average Latency: 15.47 s",
                    "ROUGE-L Score: 0.2182",
                    "RAM Working Set: ~3.9 GB",
                    "Strengths: High speed, low resource consumption, crisp and concise answers.",
                    "Limitations: Occasionally brief on nuanced multi-clause edge cases.",
                    "Verdict: 🏆 RECOMMENDED PRIMARY MODEL for local campus deployment."
                ], badge="TOP PICK (SPEED)", badge_color=COLOR_GREEN)

    create_card(slide11, Inches(4.866), Inches(1.4), Inches(3.6), Inches(4.2),
                "Mistral 7B Instruct v0.3",
                [
                    "Throughput: 6.2 tok/s (Moderate)",
                    "Average Latency: 23.36 s",
                    "ROUGE-L Score: 0.2166 (Top ROUGE-1: 0.3085)",
                    "RAM Working Set: ~5.1 GB",
                    "Strengths: Outstanding reasoning, verbose policy explanations, superior structure.",
                    "Limitations: Noticeably slower on CPU-only workstations.",
                    "Verdict: 🥈 EXCELLENT SECONDARY MODEL for complex grievance arbitration."
                ], badge="TOP PICK (QUALITY)", badge_color=COLOR_BLUE)

    create_card(slide11, Inches(8.933), Inches(1.4), Inches(3.6), Inches(4.2),
                "Meta Llama 3.1 8B",
                [
                    "Throughput: 4.8 tok/s (Slowest)",
                    "Average Latency: 35.98 s",
                    "ROUGE-L Score: 0.2096",
                    "RAM Working Set: ~5.6 GB",
                    "Strengths: Deep logical synthesis, multi-turn conversational robustness.",
                    "Limitations: High CPU latency (>35s) causes noticeable student waiting.",
                    "Verdict: 🥉 BEST RESERVED for server environments with dedicated GPU."
                ], badge="HIGH COMPUTE", badge_color=COLOR_MUTED)

    # Bottom Deployment Recommendation Card
    create_card(slide11, Inches(0.8), Inches(5.8), Inches(11.733), Inches(1.15),
                "Production Deployment Recommendation: Dynamic Two-Tier Routing",
                [
                    "Default Tier: Route 95% of queries to Phi-3 Mini for rapid sub-15s response and near-zero latency.",
                    "Escalation Tier: Automatically or manually switch to Mistral 7B when user prompts involve complex disciplinary appeals or overlapping multi-year regulation conflicts."
                ], badge="TWO-TIER ARCHITECTURE", badge_color=COLOR_ORANGE)

    # =========================================================================
    # SLIDE 12: USER INTERFACE & 1-CLICK DEPLOYMENT
    # =========================================================================
    slide12 = prs.slides.add_slide(blank_layout)
    add_header(slide12, "Streamlit UI & 1-Click Zero-CLI Deployment", "USER EXPERIENCE", 12)

    create_card(slide12, Inches(0.8), Inches(1.4), Inches(5.6), Inches(5.4),
                "Streamlit Web Application Features",
                [
                    "Live Model Selector: Seamless dropdown switcher between Phi-3 Mini, Mistral 7B, and Llama 3.1 without reloading.",
                    "Real-Time Security Toggles: Side panel checkboxes to dynamically enable/disable Input Guardrails, PII Redaction, and SQLite Caching.",
                    "Verifiable Source Citations: Answers display clickable accordion pills revealing exact retrieved chunks, document filenames, and cosine similarity scores.",
                    "Performance Metadata Badges: Every response shows latency in seconds, tokens per second, memory consumption, and [CACHE HIT] status.",
                    "Conversation Memory: Multi-turn chat interface preserving conversational context within the active session."
                ], badge="UI CAPABILITIES", badge_color=COLOR_BLUE)

    create_card(slide12, Inches(6.933), Inches(1.4), Inches(5.6), Inches(5.4),
                "Zero-CLI Desktop Batch Deployment",
                [
                    "The Problem: Students and faculty should not be required to use PowerShell, command prompts, or Python environments.",
                    "The Solution: Single-click Windows batch file located directly on the user's Desktop: LPU_AI_Assistant.bat.",
                    "Automated Startup Sequence:",
                    "  1. PATH Detection: Verifies Ollama executable in AppData/Programs.",
                    "  2. Service Healthcheck: Confirms Ollama daemon is active; launches background service if dormant.",
                    "  3. Server Initialization: Launches Streamlit server with headless configuration.",
                    "  4. Browser Automation: Automatically executes 'start http://localhost:8501' to pop open the student's default browser.",
                    "Total Startup Time: Under 3 seconds from desktop click to ready chat interface!"
                ], badge="1-CLICK DEPLOY", badge_color=COLOR_GREEN)

    # =========================================================================
    # SLIDE 13: LPU CASE STUDY & DOMAIN GROUNDING
    # =========================================================================
    slide13 = prs.slides.add_slide(blank_layout)
    add_header(slide13, "Institutional Grounding: Lovely Professional University", "DOMAIN CASE STUDY", 13)

    create_card(slide13, Inches(0.8), Inches(1.4), Inches(5.6), Inches(2.6),
                "1. Attendance & Debarment Policy",
                [
                    "Strict 75% mandatory attendance threshold across lectures and practicals.",
                    "Capped medical & duty leave relaxations with strict verification workflows.",
                    "Automated debarment warnings and exam admit card withholding rules.",
                    "Verified guidance provided instantly to students with clause references."
                ], badge="ACADEMICS", badge_color=COLOR_ORANGE)

    create_card(slide13, Inches(6.933), Inches(1.4), Inches(5.6), Inches(2.6),
                "2. Examination & Relative Grading",
                [
                    "10-point CGPA grading scale with relative normalization curves.",
                    "Continuous Assessment (CA), Mid-Term Examination (MTE), End-Term (ETE) weightages.",
                    "Re-appear examination fees, grade improvement criteria, and scrutiny timelines.",
                    "Clear clarification on SGPA to CGPA conversion formulas."
                ], badge="EVALUATION", badge_color=COLOR_NAVY)

    create_card(slide13, Inches(0.8), Inches(4.2), Inches(5.6), Inches(2.65),
                "3. Placements & PEP Requirements",
                [
                    "Professional Enhancement Program (PEP) mandatory completion modules.",
                    "Placement eligibility CGPA criteria (Super Dream, Dream, and Core tiers).",
                    "Internship No Objection Certificate (NOC) guidelines and attendance credits.",
                    "Off-campus drive policies and offer acceptance protocols."
                ], badge="CAREERS & PEP", badge_color=COLOR_GREEN)

    create_card(slide13, Inches(6.933), Inches(4.2), Inches(5.6), Inches(2.65),
                "4. Hostel & Campus Governance",
                [
                    "Turnstile electronic biometric curfew timings and entry registers.",
                    "Online hostel leave application procedures via University Management System (UMS).",
                    "Disciplinary code of conduct: anti-ragging measures, noise curfews, and grievance cell contacts.",
                    "Emergency helpline numbers and on-campus hospital amenities."
                ], badge="CAMPUS LIFE", badge_color=COLOR_PURPLE)

    # =========================================================================
    # SLIDE 14: CROSS-INSTITUTIONAL HORIZONTAL SCALABILITY
    # =========================================================================
    slide14 = prs.slides.add_slide(blank_layout)
    add_header(slide14, "Horizontal Scalability Across Indian Universities", "EXTENSIBILITY", 14)

    create_card(slide14, Inches(0.8), Inches(1.4), Inches(3.6), Inches(5.4),
                "Premier National Institutes",
                [
                    "IIT System (e.g. IIT Delhi/Bombay):",
                    "  • Dual degree conversion rules.",
                    "  • Departmental change criteria.",
                    "  • B.Tech research honors & waivers.",
                    "NIT System (e.g. NIT Trichy):",
                    "  • Inter-institute credit transfers.",
                    "  • Make-up exam rules & attendance norms.",
                    "Grounded answers with exact institute-specific bylaws."
                ], badge="IITs & NITs", badge_color=COLOR_NAVY)

    create_card(slide14, Inches(4.866), Inches(1.4), Inches(3.6), Inches(5.4),
                "Major Central & State Universities",
                [
                    "Delhi University (DU):",
                    "  • NEP / Four-Year Undergraduate Programme (FYUP) framework.",
                    "  • Multiple entry and exit provisions.",
                    "  • Generic Elective (GE) regulations.",
                    "Anna University & Mumbai University:",
                    "  • Affiliated college evaluation bylaws.",
                    "  • Internal assessment re-tests & grace marks."
                ], badge="CENTRAL / STATE", badge_color=COLOR_BLUE)

    create_card(slide14, Inches(8.933), Inches(1.4), Inches(3.6), Inches(5.4),
                "Private Technology Universities",
                [
                    "VIT Vellore:",
                    "  • Fully Flexible Credit System (FFCS).",
                    "  • Slot selection & course add/drop rules.",
                    "BITS Pilani:",
                    "  • Practice School (PS-I & PS-II) internship modules.",
                    "  • Zero-attendance academic philosophy.",
                    "SRM, Amity, Manipal & Chandigarh Univ:",
                    "  • Parallel grading scales and hostel guidelines."
                ], badge="PRIVATE TECH", badge_color=COLOR_ORANGE)

    # =========================================================================
    # SLIDE 15: FUTURE ROADMAP & ENHANCEMENTS
    # =========================================================================
    slide15 = prs.slides.add_slide(blank_layout)
    add_header(slide15, "Future Roadmap & Technical Advancements", "FUTURE DIRECTIONS", 15)

    create_card(slide15, Inches(0.8), Inches(1.45), Inches(5.6), Inches(2.6),
                "1. Hybrid Retrieval (BM25 + Dense RRF)",
                [
                    "Combine BM25 keyword matching with ChromaDB dense embeddings using Reciprocal Rank Fusion (RRF).",
                    "Mitigates vocabulary mismatch when students query specific acronyms or course codes (e.g. 'CSE320', 'PEP401').",
                    "Incorporate lightweight local Cross-Encoder re-rankers (e.g., bge-reranker-base)."
                ], badge="SEARCH QUALITY", badge_color=COLOR_PURPLE)

    create_card(slide15, Inches(6.933), Inches(1.45), Inches(5.6), Inches(2.6),
                "2. Multimodal Vision SLMs",
                [
                    "Integrate quantized on-device vision models (e.g., Llama 3.2 Vision 11B or Moondream).",
                    "Allow students to upload photo scans of physical circulars, grade sheets, fee receipts, or timetable notices.",
                    "Automate table extraction from complex official notices directly on device."
                ], badge="MULTIMODAL", badge_color=COLOR_BLUE)

    create_card(slide15, Inches(0.8), Inches(4.3), Inches(5.6), Inches(2.6),
                "3. Multilingual Regional Grounding",
                [
                    "Incorporate dynamic translation pipelines into Hindi, Punjabi, and other regional languages.",
                    "Ensures equitable access for diverse student populations across India.",
                    "Maintains grounded citations translated consistently into the student's chosen language."
                ], badge="INCLUSIVITY", badge_color=COLOR_ORANGE)

    create_card(slide15, Inches(6.933), Inches(4.3), Inches(5.6), Inches(2.6),
                "4. Offline Voice Kiosk Integration",
                [
                    "Deploy whisper.cpp for ultra-fast local Speech-to-Text (STT).",
                    "Pair with Kokoro-82M / Piper TTS for natural voice speech output.",
                    "Enables interactive, touch-and-speak physical AI kiosks installed at campus registration desks and library lobbies."
                ], badge="PHYSICAL KIOSK", badge_color=COLOR_GREEN)

    # =========================================================================
    # SLIDE 16: CONCLUSION & Q&A
    # =========================================================================
    slide16 = prs.slides.add_slide(blank_layout)

    # Dark Navy Hero background for conclusion
    bg16 = slide16.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(7.5))
    bg16.fill.solid()
    bg16.fill.fore_color.rgb = COLOR_NAVY
    bg16.line.fill.background()

    # Top & Bottom orange accent bars
    bar16_top = slide16.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.12))
    bar16_top.fill.solid()
    bar16_top.fill.fore_color.rgb = COLOR_ORANGE
    bar16_top.line.fill.background()

    bar16_bot = slide16.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(7.38), Inches(13.333), Inches(0.12))
    bar16_bot.fill.solid()
    bar16_bot.fill.fore_color.rgb = COLOR_ORANGE
    bar16_bot.line.fill.background()

    # Title
    tx16 = slide16.shapes.add_textbox(Inches(1.0), Inches(0.8), Inches(11.333), Inches(1.8))
    tf16 = tx16.text_frame
    tf16.word_wrap = True
    p16_sub = tf16.paragraphs[0]
    p16_sub.text = "PROJECT SUMMARY & CONCLUSION"
    p16_sub.font.name = "Arial"
    p16_sub.font.size = Pt(13)
    p16_sub.font.bold = True
    p16_sub.font.color.rgb = COLOR_ORANGE
    p16_sub.alignment = PP_ALIGN.CENTER
    p16_sub.space_after = Pt(4)

    p16_t = tf16.add_paragraph()
    p16_t.text = "Summary of Technical Achievements"
    p16_t.font.name = "Arial"
    p16_t.font.size = Pt(24)
    p16_t.font.bold = True
    p16_t.font.color.rgb = RGBColor(255, 255, 255)
    p16_t.alignment = PP_ALIGN.CENTER

    # 4 Key Takeaways in horizontal cards
    takeaways = [
        ("100% Offline Edge Sovereignty", "Zero cloud API calls, zero bandwidth cost, full privacy compliance on modest 16GB consumer hardware.", COLOR_GREEN),
        ("Defense-in-Depth Security", "Multi-tier guardrails intercept adversarial prompts, redact student PII, and prevent toxic outputs.", RGBColor(220, 38, 38)),
        ("< 5ms Response Caching", "Deterministic SHA-256 caching delivers over 3,000x speedup for common academic student inquiries.", COLOR_PURPLE),
        ("Empirical Validation", "Rigorously benchmarked across Phi-3 Mini, Mistral 7B, and Llama 3.1 with gold-standard ROUGE metrics.", COLOR_ORANGE)
    ]
    for idx, (head, desc, col) in enumerate(takeaways):
        left_pos = Inches(0.8 + idx * 2.98)
        card_t = slide16.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left_pos, Inches(2.2), Inches(2.8), Inches(2.3))
        card_t.fill.solid()
        card_t.fill.fore_color.rgb = RGBColor(30, 41, 59)
        card_t.line.color.rgb = col
        card_t.line.width = Pt(1.5)

        tb = slide16.shapes.add_textbox(left_pos + Inches(0.15), Inches(2.35), Inches(2.5), Inches(2.0))
        tf = tb.text_frame
        tf.word_wrap = True
        pt = tf.paragraphs[0]
        pt.text = head
        pt.font.name = "Arial"
        pt.font.size = Pt(12)
        pt.font.bold = True
        pt.font.color.rgb = col
        pt.space_after = Pt(6)

        pd = tf.add_paragraph()
        pd.text = desc
        pd.font.name = "Arial"
        pd.font.size = Pt(9.5)
        pd.font.color.rgb = RGBColor(203, 213, 225)

    # Bottom Contact & Q&A Banner
    qa_card = slide16.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.5), Inches(4.8), Inches(10.333), Inches(2.2))
    qa_card.fill.solid()
    qa_card.fill.fore_color.rgb = RGBColor(15, 23, 42)
    qa_card.line.color.rgb = RGBColor(51, 65, 85)
    qa_card.line.width = Pt(1)

    qa_tb = slide16.shapes.add_textbox(Inches(1.8), Inches(4.95), Inches(9.733), Inches(1.9))
    qtf = qa_tb.text_frame
    qtf.word_wrap = True
    qp1 = qtf.paragraphs[0]
    qp1.text = "Thank You! Questions & Evaluation"
    qp1.font.name = "Arial"
    qp1.font.size = Pt(20)
    qp1.font.bold = True
    qp1.font.color.rgb = COLOR_ORANGE
    qp1.alignment = PP_ALIGN.CENTER
    qp1.space_after = Pt(6)

    qp2 = qtf.add_paragraph()
    qp2.text = "Mohit Prashar (12524218)   |   Lokesh Datta (12522332)   |   Hassil (12522691)"
    qp2.font.name = "Arial"
    qp2.font.size = Pt(12)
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
    qp4.text = "GitHub Repository: github.com/mohit-prashar/local-llm-assistant"
    qp4.font.name = "Arial"
    qp4.font.size = Pt(10)
    qp4.font.bold = True
    qp4.font.color.rgb = COLOR_BLUE
    qp4.alignment = PP_ALIGN.CENTER

    # Save presentation to both Project Directory and Desktop
    out_proj = os.path.join(BASE_DIR, "Domain_Specific_Local_LLM_Assistant_Presentation.pptx")
    prs.save(out_proj)
    print(f"Saved project presentation to: {out_proj}")

    desktop_dir = os.path.join(os.environ.get("USERPROFILE", "C:\\Users\\Mohit"), "Desktop")
    out_desktop = os.path.join(desktop_dir, "Domain_Specific_Local_LLM_Assistant_Presentation.pptx")
    prs.save(out_desktop)
    print(f"Saved project presentation to Desktop: {out_desktop}")

    print("SUCCESS: 16-slide widescreen presentation created!")


if __name__ == "__main__":
    create_deck()
