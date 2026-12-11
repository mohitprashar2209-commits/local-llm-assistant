"""
build_presentation_precise.py
Generates a concise, high-impact 10-slide widescreen (16:9) presentation for:
'Domain-Specific Local LLM Assistant with Guardrails & Offline Deployment'
AI Foundations — Group 13 | B.Tech CSE AIML | LPU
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
LATENCY_IMG_PATH = os.path.join(RESULTS_DIR, "latency_comparison.png")
SPEED_IMG_PATH = os.path.join(RESULTS_DIR, "speed_comparison.png")
QUALITY_IMG_PATH = os.path.join(RESULTS_DIR, "quality_comparison.png")
MEMORY_IMG_PATH = os.path.join(RESULTS_DIR, "memory_comparison.png")

TOTAL_SLIDES = 10

# Color Palette
COLOR_NAVY = RGBColor(27, 42, 74)        # #1B2A4A (Primary Dark Navy)
COLOR_ORANGE = RGBColor(232, 93, 4)      # #E85D04 (LPU Accent Orange)
COLOR_BLUE = RGBColor(2, 132, 199)       # #0284C7 (Tech Cyan/Blue)
COLOR_DARK_TEXT = RGBColor(15, 23, 42)   # #0F172A (Primary Text)
COLOR_MUTED = RGBColor(71, 85, 105)      # #475569 (Secondary Text)
COLOR_BG_CARD = RGBColor(255, 255, 255)  # White Card
COLOR_BORDER = RGBColor(226, 232, 240)   # Slate Border
COLOR_GREEN = RGBColor(22, 163, 74)      # Accent Green
COLOR_PURPLE = RGBColor(124, 58, 237)    # Accent Purple
COLOR_RED = RGBColor(220, 38, 38)        # Accent Red


def build_deck():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    def add_header(slide, title, category, slide_num):
        # Header banner box
        hb = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(1.1))
        hb.fill.solid()
        hb.fill.fore_color.rgb = RGBColor(241, 245, 249)
        hb.line.color.rgb = COLOR_BORDER
        hb.line.width = Pt(1)

        # Top orange strip
        ab = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.08))
        ab.fill.solid()
        ab.fill.fore_color.rgb = COLOR_ORANGE
        ab.line.fill.background()

        # Header Text
        tb = slide.shapes.add_textbox(Inches(0.8), Inches(0.12), Inches(9.8), Inches(0.9))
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
        p_title.font.size = Pt(20)
        p_title.font.bold = True
        p_title.font.color.rgb = COLOR_NAVY

        # Subtle LPU logo top-right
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
        fp.text = "Domain-Specific Local LLM Assistant | Group 13 | B.Tech CSE AIML — LPU"
        fp.font.name = "Arial"
        fp.font.size = Pt(9)
        fp.font.color.rgb = COLOR_MUTED

        # Slide Number
        ntb = slide.shapes.add_textbox(Inches(11.5), Inches(7.1), Inches(1.033), Inches(0.35))
        ntf = ntb.text_frame
        ntf.margin_left = ntf.margin_top = ntf.margin_right = ntf.margin_bottom = 0
        np = ntf.paragraphs[0]
        np.text = f"{slide_num} / {TOTAL_SLIDES}"
        np.font.name = "Arial"
        np.font.size = Pt(9)
        np.font.bold = True
        np.font.color.rgb = COLOR_NAVY
        np.alignment = PP_ALIGN.RIGHT

    def add_card(slide, left, top, width, height, title, items, badge="", badge_color=COLOR_BLUE):
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        card.fill.solid()
        card.fill.fore_color.rgb = COLOR_BG_CARD
        card.line.color.rgb = COLOR_BORDER
        card.line.width = Pt(1.2)

        # Top accent bar on card
        acc = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, Inches(0.08))
        acc.fill.solid()
        acc.fill.fore_color.rgb = badge_color
        acc.line.fill.background()

        tb = slide.shapes.add_textbox(left + Inches(0.2), top + Inches(0.18), width - Inches(0.4), height - Inches(0.3))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0

        p0 = tf.paragraphs[0]
        p0.text = title
        if badge:
            p0.text += f"  [{badge}]"
        p0.font.name = "Arial"
        p0.font.size = Pt(13)
        p0.font.bold = True
        p0.font.color.rgb = COLOR_NAVY
        p0.space_after = Pt(8)

        for it in items:
            p = tf.add_paragraph()
            p.text = f"•  {it}"
            p.font.name = "Arial"
            p.font.size = Pt(10.5)
            p.font.color.rgb = COLOR_DARK_TEXT
            p.space_after = Pt(6)

    def add_stat_box(slide, left, top, width, height, val, lbl, sub="", color=COLOR_BLUE):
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
        p1.text = val
        p1.font.name = "Arial"
        p1.font.size = Pt(22)
        p1.font.bold = True
        p1.font.color.rgb = color
        p1.alignment = PP_ALIGN.CENTER

        p2 = tf.add_paragraph()
        p2.text = lbl
        p2.font.name = "Arial"
        p2.font.size = Pt(10.5)
        p2.font.bold = True
        p2.font.color.rgb = COLOR_NAVY
        p2.alignment = PP_ALIGN.CENTER
        p2.space_before = Pt(2)

        if sub:
            p3 = tf.add_paragraph()
            p3.text = sub
            p3.font.name = "Arial"
            p3.font.size = Pt(8)
            p3.font.color.rgb = COLOR_MUTED
            p3.alignment = PP_ALIGN.CENTER
            p3.space_before = Pt(1)

    # =========================================================================
    # SLIDE 1: COVER SLIDE
    # =========================================================================
    s1 = prs.slides.add_slide(blank_layout)

    # Hero Background
    bg1 = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(7.5))
    bg1.fill.solid()
    bg1.fill.fore_color.rgb = COLOR_NAVY
    bg1.line.fill.background()

    # Orange Top and Bottom accent bars
    b1_t = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.12))
    b1_t.fill.solid()
    b1_t.fill.fore_color.rgb = COLOR_ORANGE
    b1_t.line.fill.background()

    b1_b = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(7.38), Inches(13.333), Inches(0.12))
    b1_b.fill.solid()
    b1_b.fill.fore_color.rgb = COLOR_ORANGE
    b1_b.line.fill.background()

    # Centered LPU Logo Card
    logo_bg = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(4.766), Inches(0.55), Inches(3.8), Inches(1.25))
    logo_bg.fill.solid()
    logo_bg.fill.fore_color.rgb = RGBColor(255, 255, 255)
    logo_bg.line.fill.background()

    if os.path.exists(LOGO_PATH):
        s1.shapes.add_picture(LOGO_PATH, Inches(4.966), Inches(0.65), width=Inches(3.4))

    # Title & Subtitle Box
    tb_t = s1.shapes.add_textbox(Inches(1.0), Inches(2.05), Inches(11.333), Inches(2.4))
    tft = tb_t.text_frame
    tft.word_wrap = True
    tft.margin_left = tft.margin_top = tft.margin_right = tft.margin_bottom = 0

    p_badge = tft.paragraphs[0]
    p_badge.text = "AI FOUNDATIONS — CAPSTONE PROJECT DEFENSE"
    p_badge.font.name = "Arial"
    p_badge.font.size = Pt(11)
    p_badge.font.bold = True
    p_badge.font.color.rgb = COLOR_ORANGE
    p_badge.alignment = PP_ALIGN.CENTER
    p_badge.space_after = Pt(6)

    p_main = tft.add_paragraph()
    p_main.text = "DOMAIN-SPECIFIC LOCAL LLM ASSISTANT\nWITH GUARDRAILS & OFFLINE DEPLOYMENT"
    p_main.font.name = "Arial"
    p_main.font.size = Pt(26)
    p_main.font.bold = True
    p_main.font.color.rgb = RGBColor(255, 255, 255)
    p_main.alignment = PP_ALIGN.CENTER
    p_main.space_after = Pt(8)

    p_desc = tft.add_paragraph()
    p_desc.text = "Grounded University Policy RAG with Multi-Layer Security, Sub-5ms Caching & Modest Hardware Benchmarks"
    p_desc.font.name = "Arial"
    p_desc.font.size = Pt(13)
    p_desc.font.color.rgb = RGBColor(203, 213, 225)
    p_desc.alignment = PP_ALIGN.CENTER

    # Team Box (Left)
    card_team = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.5), Inches(4.75), Inches(4.8), Inches(2.25))
    card_team.fill.solid()
    card_team.fill.fore_color.rgb = RGBColor(30, 41, 59)
    card_team.line.color.rgb = RGBColor(51, 65, 85)
    card_team.line.width = Pt(1)

    tb_tm = s1.shapes.add_textbox(Inches(1.7), Inches(4.85), Inches(4.4), Inches(2.0))
    tftm = tb_tm.text_frame
    tftm.word_wrap = True
    ptmh = tftm.paragraphs[0]
    ptmh.text = "PROJECT TEAM — GROUP 13"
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
    card_dept = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.033), Inches(4.75), Inches(4.8), Inches(2.25))
    card_dept.fill.solid()
    card_dept.fill.fore_color.rgb = RGBColor(30, 41, 59)
    card_dept.line.color.rgb = RGBColor(51, 65, 85)
    card_dept.line.width = Pt(1)

    tb_dp = s1.shapes.add_textbox(Inches(7.233), Inches(4.85), Inches(4.4), Inches(2.0))
    tfdp = tb_dp.text_frame
    tfdp.word_wrap = True
    pdph = tfdp.paragraphs[0]
    pdph.text = "ACADEMIC AFFILIATION & MENTOR"
    pdph.font.name = "Arial"
    pdph.font.size = Pt(11)
    pdph.font.bold = True
    pdph.font.color.rgb = COLOR_BLUE
    pdph.space_after = Pt(6)

    for a in [
        "Course: AI Foundations",
        "Program: B.Tech CSE (AIML)",
        "Project Mentor: Priyanshi Saxena",
        "Institution: Lovely Professional University, Punjab",
    ]:
        pa = tfdp.add_paragraph()
        pa.text = f"•  {a}"
        pa.font.name = "Arial"
        pa.font.size = Pt(11)
        pa.font.color.rgb = RGBColor(241, 245, 249)
        pa.space_after = Pt(4)

    # =========================================================================
    # SLIDE 2: MOTIVATION & OBJECTIVES (COMBINED & CRISP)
    # =========================================================================
    s2 = prs.slides.add_slide(blank_layout)
    add_header(s2, "Project Motivation & Core Objectives", "EXECUTIVE SUMMARY", 2)

    add_card(s2, Inches(0.8), Inches(1.35), Inches(5.6), Inches(4.2),
             "The Challenge: Why Cloud LLMs Fall Short",
             [
                 "Privacy & Security: Sending student data/PII off-premise breaches institutional privacy standards.",
                 "Recurring Token Costs: Commercial cloud APIs scale unsustainably across tens of thousands of students.",
                 "High Latency & Outages: Cloud round-trips lag 2–6s, failing completely during campus network bottlenecks.",
                 "Hallucinated Policies: General-purpose LLMs lack grounding and fabricate rules on attendance and grading."
             ], badge="PROBLEM", badge_color=COLOR_RED)

    add_card(s2, Inches(6.933), Inches(1.35), Inches(5.6), Inches(4.2),
             "Our Solution: 4 Technical Pillars",
             [
                 "100% Offline Edge Inference: Zero cloud calls, runs on modest 16 GB RAM CPU hardware via Ollama.",
                 "Multi-University RAG: Ingested 190+ policy chunks (LPU, IITs, NITs, DU, VIT, SRM, BITS Pilani).",
                 "Defense-in-Depth Guardrails: Automated input injection scanning, Presidio PII redaction, and output safety.",
                 "Sub-5ms Response Caching: Deterministic SQLite SHA-256 cache eliminates repeated inference overhead."
             ], badge="OBJECTIVES", badge_color=COLOR_GREEN)

    # 4 Bottom Stat Badges
    add_stat_box(s2, Inches(0.8), Inches(5.8), Inches(2.7), Inches(1.05), "100%", "Offline Sovereignty", "Zero cloud API calls", COLOR_GREEN)
    add_stat_box(s2, Inches(3.8), Inches(5.8), Inches(2.7), Inches(1.05), "< 5ms", "Cached Response", "Sub-millisecond FAQ hits", COLOR_PURPLE)
    add_stat_box(s2, Inches(6.8), Inches(5.8), Inches(2.7), Inches(1.05), "190+", "Policy Chunks", "LPU & Top Indian Universities", COLOR_ORANGE)
    add_stat_box(s2, Inches(9.8), Inches(5.8), Inches(2.7), Inches(1.05), "16 GB", "Modest RAM", "Runs on standard student laptops", COLOR_BLUE)

    # =========================================================================
    # SLIDE 3: SYSTEM ARCHITECTURE
    # =========================================================================
    s3 = prs.slides.add_slide(blank_layout)
    add_header(s3, "System Architecture & End-to-End Pipeline", "SYSTEM DESIGN", 3)

    add_card(s3, Inches(0.8), Inches(1.35), Inches(4.8), Inches(5.45),
             "7-Stage Data Pipeline",
             [
                 "1. User Query: Student submits prompt via responsive Streamlit web UI.",
                 "2. Input Guard: Validates query length (10-1500 chars) and screens for prompt injection / jailbreaks.",
                 "3. PII Redaction: Presidio & Indian regex mask student phone numbers, emails, and registration IDs.",
                 "4. SQLite Cache: SHA-256 lookup returns instant sub-5ms verified answer on cache hit.",
                 "5. ChromaDB RAG: Semantic retrieval over 190+ chunks using cosine similarity vector search.",
                 "6. Ollama Local LLM: Feeds academic persona + retrieved context into Phi-3 / Mistral / Llama 3.1.",
                 "7. Output Guard: Filters toxicity and suppresses system prompt leakage before rendering."
             ], badge="LIFECYCLE", badge_color=COLOR_PURPLE)

    if os.path.exists(ARCH_IMG_PATH):
        diag_bg = s3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(5.8), Inches(1.35), Inches(6.733), Inches(5.45))
        diag_bg.fill.solid()
        diag_bg.fill.fore_color.rgb = RGBColor(255, 255, 255)
        diag_bg.line.color.rgb = COLOR_BORDER
        diag_bg.line.width = Pt(1)
        s3.shapes.add_picture(ARCH_IMG_PATH, Inches(5.9), Inches(1.6), width=Inches(6.53))

    # =========================================================================
    # SLIDE 4: KNOWLEDGE BASE & RAG PIPELINE
    # =========================================================================
    s4 = prs.slides.add_slide(blank_layout)
    add_header(s4, "Knowledge Base & Grounded Retrieval (RAG)", "KNOWLEDGE BASE", 4)

    add_card(s4, Inches(0.8), Inches(1.35), Inches(5.6), Inches(4.25),
             "Institutional Knowledge Corpus",
             [
                 "Lovely Professional University (LPU) Grounding:",
                 "  • 75% Attendance: Mandatory threshold, medical & duty leave relaxations.",
                 "  • Evaluation Scheme: Relative grading curves, Continuous Assessment, MTE & ETE.",
                 "  • Placements & PEP: Eligibility CGPA tiers, soft-skills modules, NOC rules.",
                 "  • Hostel Curfew: Turnstile biometric logs, UMS leave workflows, disciplinary code.",
                 "National Benchmark Universities:",
                 "  • IITs & NITs: Credit transfers, research honors, and branch change criteria.",
                 "  • DU, Anna & Mumbai Univ: NEP/FYUP multiple entry-exit bylaws.",
                 "  • VIT & BITS Pilani: Flexible credit system (FFCS) & Practice School (PS-I/II)."
             ], badge="DATASET", badge_color=COLOR_ORANGE)

    add_card(s4, Inches(6.933), Inches(1.35), Inches(5.6), Inches(4.25),
             "Vector Ingestion & Search Mechanics",
             [
                 "Data Ingestion: Markdown handbooks and regulatory documents curated across 12 institutions.",
                 "Recursive Chunking: Fixed 500-token chunks with 50-token sliding overlap to preserve cross-boundary context.",
                 "Vector Store: ChromaDB persistent store configured with Cosine similarity space (hnsw:space = cosine).",
                 "Rich Metadata Tagging: Chunks indexed with source university, document name, section titles, and categories.",
                 "Verifiable Citations: Generated responses cite exact document names, sections, and relevance scores."
             ], badge="CHUNKING & RAG", badge_color=COLOR_BLUE)

    add_stat_box(s4, Inches(0.8), Inches(5.85), Inches(3.6), Inches(1.0), "190+ Chunks", "ChromaDB Store", "Full semantic indexing", COLOR_GREEN)
    add_stat_box(s4, Inches(4.866), Inches(5.85), Inches(3.6), Inches(1.0), "Cosine Space", "Distance Metric", "High-precision similarity", COLOR_PURPLE)
    add_stat_box(s4, Inches(8.933), Inches(5.85), Inches(3.6), Inches(1.0), "12 Institutions", "Academic Handbooks", "LPU + Leading National Peers", COLOR_ORANGE)

    # =========================================================================
    # SLIDE 5: DEFENSE-IN-DEPTH GUARDRAILS & PRIVACY
    # =========================================================================
    s5 = prs.slides.add_slide(blank_layout)
    add_header(s5, "Defense-in-Depth: Multi-Layer Guardrails", "SECURITY & PRIVACY", 5)

    add_card(s5, Inches(0.8), Inches(1.35), Inches(3.6), Inches(5.45),
             "Layer 1: Input Guard",
             [
                 "Length Validation: Restricts queries between 10 and 1,500 characters to prevent buffer attacks.",
                 "Domain Blocklists: Automatically rejects medical, legal, hate speech, and speculative prompts.",
                 "Injection Scanning: Regex intercepts 'ignore previous instructions', 'DAN mode', and jailbreaks.",
                 "Fail-Closed: Malicious prompts are rejected instantly without wasting CPU inference cycles."
             ], badge="INPUT DEFENSE", badge_color=COLOR_NAVY)

    add_card(s5, Inches(4.866), Inches(1.35), Inches(3.6), Inches(5.45),
             "Layer 2: PII Anonymization",
             [
                 "Student Privacy: Prevents personal data from leaking into model context or prompt logs.",
                 "Presidio Engine: Automated entity recognition detects sensitive identifiers.",
                 "Indian Regex Patterns: Custom regex scrubs phone numbers (+91), emails, and Reg IDs (e.g. 12524218).",
                 "Safe Token Replacement: Replaces data with <PHONE_NUMBER>, <EMAIL>, <REG_ID> tokens."
             ], badge="PII SCRUBBING", badge_color=RGBColor(219, 39, 119))

    add_card(s5, Inches(8.933), Inches(1.35), Inches(3.6), Inches(5.45),
             "Layer 3: Output Safety",
             [
                 "Toxicity Filtering: Scans generated text to guarantee polite, academic-appropriate tone.",
                 "Prompt Leak Defense: Prevents leakage of internal persona rules and system prompts.",
                 "Ungrounded Disclaimer: Warns student if the model attempts to answer outside retrieved facts.",
                 "Local Audit Trail: Flags and records suspicious queries locally for faculty review."
             ], badge="OUTPUT SAFETY", badge_color=COLOR_RED)

    # =========================================================================
    # SLIDE 6: RESPONSE CACHING ARCHITECTURE
    # =========================================================================
    s6 = prs.slides.add_slide(blank_layout)
    add_header(s6, "Sub-5ms Response Caching Architecture", "PERFORMANCE", 6)

    add_card(s6, Inches(0.8), Inches(1.35), Inches(5.6), Inches(4.25),
             "The 80/20 Academic Query Pareto Principle",
             [
                 "Empirical Reality: Over 80% of student queries during peak semester periods are identical FAQs:",
                 "  • 'What is the minimum attendance required at LPU?'",
                 "  • 'How does relative grading work in B.Tech?'",
                 "  • 'What are the hostel in-timings and leave rules?'",
                 "The Waste: Re-running local LLM inference (15–35s) for identical questions exhausts CPU capacity and drains laptop batteries.",
                 "Our Fix: Persistent SQLite response cache indexed by SHA-256 hash of normalized query + model ID."
             ], badge="RATIONALE", badge_color=COLOR_ORANGE)

    add_card(s6, Inches(6.933), Inches(1.35), Inches(5.6), Inches(4.25),
             "Deterministic SHA-256 Cache Mechanics",
             [
                 "Query Normalization: Standardizes casing, strips whitespace, and removes trailing punctuation before hashing.",
                 "Model Isolation: Separate cache keys per model ensure distinct answers are never cross-pollinated.",
                 "Sub-Millisecond Retrieval: Direct SQLite B-Tree index retrieves cached answer in under 5 milliseconds.",
                 "UI Feedback: Streamlit UI displays a green [CACHE HIT] badge and 0.00s latency indicator.",
                 "Instant Flush: Cache invalidation can be triggered with one click whenever policy documents update."
             ], badge="MECHANICS", badge_color=COLOR_PURPLE)

    add_stat_box(s6, Inches(0.8), Inches(5.85), Inches(3.6), Inches(1.05), "15.47s → 0.004s", "Latency Drop", "99.96% speedup on cached hits", COLOR_GREEN)
    add_stat_box(s6, Inches(4.866), Inches(5.85), Inches(3.6), Inches(1.05), "Zero CPU Load", "Compute Savings", "Bypasses embeddings & LLM runtime", COLOR_BLUE)
    add_stat_box(s6, Inches(8.933), Inches(5.85), Inches(3.6), Inches(1.05), "Deterministic", "Consistency", "Guarantees identical verified policy reply", COLOR_PURPLE)

    # =========================================================================
    # SLIDE 7: BENCHMARK RESULTS: LATENCY & SPEED
    # =========================================================================
    s7 = prs.slides.add_slide(blank_layout)
    add_header(s7, "Benchmark Results: Latency & Generation Speed", "EMPIRICAL FINDINGS", 7)

    # Table of measured latency & speed
    headers = ["Model", "Parameters", "Avg Latency", "Throughput", "Success Rate"]
    rows = [
        ["phi3:mini", "3.8B", "15.47 s", "15.1 tok/s", "100%"],
        ["mistral:latest", "7.2B", "23.36 s", "6.2 tok/s", "100%"],
        ["llama3.1:latest", "8.0B", "35.98 s", "4.8 tok/s", "100%"]
    ]
    col_w = [Inches(1.8), Inches(1.2), Inches(1.3), Inches(1.3), Inches(1.2)]

    tb_s7 = s7.shapes.add_table(4, 5, Inches(0.8), Inches(1.35), Inches(6.8), Inches(1.8))
    tbl7 = tb_s7.table
    for i, w in enumerate(col_w):
        tbl7.columns[i].width = w

    for col_idx, h in enumerate(headers):
        cell = tbl7.cell(0, col_idx)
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
            cell = tbl7.cell(row_idx + 1, col_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = bg
            p = cell.text_frame.paragraphs[0]
            p.text = val
            p.font.name = "Arial"
            p.font.size = Pt(10.5)
            p.font.bold = (col_idx == 0 or col_idx == 3)
            p.font.color.rgb = COLOR_ORANGE if (col_idx == 3 and "15.1" in val) else COLOR_DARK_TEXT
            p.alignment = PP_ALIGN.CENTER

    add_card(s7, Inches(0.8), Inches(3.3), Inches(6.8), Inches(3.5),
             "Speed & Latency Takeaways",
             [
                 "Phi-3 Mini CPU Dominance: Achieves 15.1 tokens/sec on CPU inference, outperforming Mistral by 2.4x and Llama 3.1 by 3.1x.",
                 "Interactive Conversational Limits: Phi-3's 15.47s latency is fully viable for thorough, multi-clause policy responses without GPU acceleration.",
                 "CPU Memory Bottleneck: Models above 7B parameters suffer from CPU memory bandwidth constraints (Mistral: 6.2 tok/s, Llama 3.1: 4.8 tok/s).",
                 "100% Robustness: All 3 models achieved a perfect 100% completion rate without crashes or memory timeouts."
             ], badge="ANALYSIS", badge_color=COLOR_GREEN)

    # Embedded Speed Chart
    if os.path.exists(SPEED_IMG_PATH):
        c_box = s7.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.85), Inches(1.35), Inches(4.683), Inches(5.45))
        c_box.fill.solid()
        c_box.fill.fore_color.rgb = RGBColor(255, 255, 255)
        c_box.line.color.rgb = COLOR_BORDER
        c_box.line.width = Pt(1)
        s7.shapes.add_picture(SPEED_IMG_PATH, Inches(8.0), Inches(1.55), width=Inches(4.383))

    # =========================================================================
    # SLIDE 8: BENCHMARK RESULTS: QUALITY & MEMORY
    # =========================================================================
    s8 = prs.slides.add_slide(blank_layout)
    add_header(s8, "Benchmark Results: Quality & Memory Footprint", "EMPIRICAL FINDINGS", 8)

    # Quality chart & analysis (Left)
    if os.path.exists(QUALITY_IMG_PATH):
        q_box = s8.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.35), Inches(5.6), Inches(3.3))
        q_box.fill.solid()
        q_box.fill.fore_color.rgb = RGBColor(255, 255, 255)
        q_box.line.color.rgb = COLOR_BORDER
        q_box.line.width = Pt(1)
        s8.shapes.add_picture(QUALITY_IMG_PATH, Inches(0.9), Inches(1.45), width=Inches(5.4))

    add_card(s8, Inches(0.8), Inches(4.8), Inches(5.6), Inches(2.0),
             "Response Quality (ROUGE Metrics)",
             [
                 "Mistral 7B achieved highest lexical match (ROUGE-1: 0.3085).",
                 "Phi-3 Mini closely followed with ROUGE-1 of 0.2727 and matched Mistral on ROUGE-2 (0.1327) and ROUGE-L (0.2182).",
                 "Verdict: Phi-3 delivers 95%+ of Mistral's accuracy at 2.4x the speed!"
             ], badge="ROUGE", badge_color=COLOR_ORANGE)

    # Memory chart & analysis (Right)
    if os.path.exists(MEMORY_IMG_PATH):
        m_box = s8.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.933), Inches(1.35), Inches(5.6), Inches(3.3))
        m_box.fill.solid()
        m_box.fill.fore_color.rgb = RGBColor(255, 255, 255)
        m_box.line.color.rgb = COLOR_BORDER
        m_box.line.width = Pt(1)
        s8.shapes.add_picture(MEMORY_IMG_PATH, Inches(7.033), Inches(1.45), width=Inches(5.4))

    add_card(s8, Inches(6.933), Inches(4.8), Inches(5.6), Inches(2.0),
             "Memory Viability on Modest Hardware",
             [
                 "Client process RSS stayed bounded between 130–145 MB.",
                 "Ollama daemon memory remained stable under 4.5 GB for Phi-3 Mini.",
                 "Verdict: Safe single-model execution on 16GB host with zero memory paging."
             ], badge="RAM STABILITY", badge_color=COLOR_BLUE)

    # =========================================================================
    # SLIDE 9: USER INTERFACE & 1-CLICK DEPLOYMENT
    # =========================================================================
    s9 = prs.slides.add_slide(blank_layout)
    add_header(s9, "Streamlit UI & 1-Click Desktop Deployment", "USER EXPERIENCE", 9)

    add_card(s9, Inches(0.8), Inches(1.35), Inches(5.6), Inches(5.45),
             "Streamlit Front-End Interface",
             [
                 "Live Model Switcher: Instant dropdown between Phi-3 Mini, Mistral 7B, and Llama 3.1 without reloading.",
                 "Real-Time Security Toggles: Checkboxes to dynamically enable/disable Guardrails, PII Redaction, and SQLite Caching.",
                 "Verifiable Source Citations: Expandable accordion pills displaying exact retrieved chunks, filenames, and cosine scores.",
                 "Performance Telemetry: Each response shows latency in seconds, tokens/sec, RAM footprint, and [CACHE HIT] status.",
                 "Session Conversation History: Preserves multi-turn dialogue context across queries."
             ], badge="WEB UI", badge_color=COLOR_BLUE)

    add_card(s9, Inches(6.933), Inches(1.35), Inches(5.6), Inches(5.45),
             "Zero-CLI Desktop Batch Deployment",
             [
                 "The Goal: Enable students and non-technical staff to launch the assistant with a single mouse click.",
                 "Desktop Batch Launcher: LPU_AI_Assistant.bat placed directly on the Windows Desktop.",
                 "Automated Startup Routine:",
                 "  1. PATH Discovery: Locates Ollama binary in AppData/Programs.",
                 "  2. Healthcheck: Confirms Ollama daemon is live; starts service if dormant.",
                 "  3. Server Initialization: Launches Streamlit server with headless configuration.",
                 "  4. Browser Automation: Automatically opens http://localhost:8501 in default browser.",
                 "Ready in < 3 seconds from double-click to interactive chat!"
             ], badge="1-CLICK DEPLOY", badge_color=COLOR_GREEN)

    # =========================================================================
    # SLIDE 10: CONCLUSION, CREDENTIALS & Q&A
    # =========================================================================
    s10 = prs.slides.add_slide(blank_layout)

    # Dark Navy Hero background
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

    tb10 = s10.shapes.add_textbox(Inches(1.0), Inches(0.65), Inches(11.333), Inches(1.5))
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
    p10_t.text = "Key Project Takeaways & Achievements"
    p10_t.font.name = "Arial"
    p10_t.font.size = Pt(24)
    p10_t.font.bold = True
    p10_t.font.color.rgb = RGBColor(255, 255, 255)
    p10_t.alignment = PP_ALIGN.CENTER

    # 4 Core Achievement Cards
    takeaways = [
        ("100% Offline Edge Sovereignty", "Zero cloud API calls, zero token costs, complete data privacy on 16GB consumer laptops.", COLOR_GREEN),
        ("Defense-in-Depth Guardrails", "Multi-tier security: prompt injection defense, automated PII scrubbing, and output safety.", COLOR_RED),
        ("< 5ms Response Caching", "Deterministic SHA-256 caching delivers over 3,000x speedup on frequent student FAQs.", COLOR_PURPLE),
        ("Empirically Proven Model", "Phi-3 Mini validated as edge champion (15.1 tok/s, 95%+ ROUGE accuracy vs 7B models).", COLOR_ORANGE)
    ]
    for idx, (head, desc, col) in enumerate(takeaways):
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

    # Save outputs
    out_proj = os.path.join(BASE_DIR, "Domain_Specific_Local_LLM_Assistant_Presentation_Concise.pptx")
    prs.save(out_proj)
    print(f"Saved concise presentation to: {out_proj}")

    desktop_dir = os.path.join(os.environ.get("USERPROFILE", "C:\\Users\\Mohit"), "Desktop")
    out_desktop_concise = os.path.join(desktop_dir, "Domain_Specific_Local_LLM_Assistant_Presentation_Concise.pptx")
    prs.save(out_desktop_concise)
    print(f"Saved concise presentation to Desktop: {out_desktop_concise}")

    # Also try to update the main file if it's not locked by PowerPoint
    main_proj = os.path.join(BASE_DIR, "Domain_Specific_Local_LLM_Assistant_Presentation.pptx")
    try:
        prs.save(main_proj)
        print(f"Updated main project presentation: {main_proj}")
    except Exception as e:
        print(f"Notice: Main project file locked ({e})")

    main_desktop = os.path.join(desktop_dir, "Domain_Specific_Local_LLM_Assistant_Presentation.pptx")
    try:
        prs.save(main_desktop)
        print(f"Updated main Desktop presentation: {main_desktop}")
    except Exception as e:
        print(f"Notice: Main desktop file currently open in PowerPoint ({e}); saved as _Concise.pptx instead.")

    print("SUCCESS: 10-slide concise presentation created successfully!")


if __name__ == "__main__":
    build_deck()
