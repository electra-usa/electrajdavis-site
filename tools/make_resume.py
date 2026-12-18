#!/usr/bin/env python3
"""One-page resume PDF built from the same facts as the CV. Run: python3 tools/make_resume.py"""
import os
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, HRFlowable, KeepTogether
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "Electra-Davis-Resume-v1.pdf")
B = "Helvetica"; ink = colors.HexColor("#0c0c0c"); soft = colors.HexColor("#4d4a46")
name = ParagraphStyle("n", fontName="Helvetica-Bold", fontSize=20, leading=24, textColor=ink)
sub = ParagraphStyle("s", fontName=B, fontSize=9.5, leading=13, textColor=soft)
h = ParagraphStyle("h", fontName="Helvetica-Bold", fontSize=10.5, leading=14, textColor=ink, spaceBefore=9, spaceAfter=2)
body = ParagraphStyle("b", fontName=B, fontSize=9.5, leading=13, textColor=ink)
role = ParagraphStyle("r", parent=body, fontName="Helvetica-Bold", spaceBefore=5)
meta = ParagraphStyle("m", parent=body, textColor=soft)
bul = ParagraphStyle("u", parent=body, leftIndent=11, bulletIndent=2)
S = []
S += [Paragraph("Electra J. Davis, MBA", name), Paragraph("New Orleans, LA &nbsp;|&nbsp; electra@simplifies.systems &nbsp;|&nbsp; linkedin.com/in/electrajdavis &nbsp;|&nbsp; electrajdavis.me", sub), Spacer(1, 5), HRFlowable(width="100%", thickness=1.2, color=ink), Spacer(1, 5)]
S += [Paragraph("Operations leader and U.S. Army retiree with 20+ years running complex workflows, people and change. MBA in Data Analytics and Marketing. I now build AI and automations for the operations side of a business.", body)]
def job(title, org, dates, pts):
    S.append(KeepTogether([Paragraph(title, role), Paragraph(f"{org} &nbsp;|&nbsp; {dates}", meta)] + [Paragraph(p, bul, bulletText="\u2022") for p in pts]))
S.append(Paragraph("EXPERIENCE", h))
job("AI and automation", "Independent practice", "Aug 2025 to present", ["Build AI tools, skills and multi-step automations with Claude, Make and Airtable, with human review built in.", "Teach AI setup and knowledge management online through a Skool community and summit talks.", "Design working rules and guardrails so AI can take on routine work within approved limits."])
job("Deputy Director, Organizational Transformation and Workforce Operations", "U.S. Army, United States and Europe", "Apr 2019 to Jun 2023", ["Senior advisor during a large-scale restructuring, turning decisions into reporting lines, assignments and training.", "Led workforce operations, readiness and compliance across six locations and four time zones.", "Directed 8+ initiatives at once and governed 21 standard operating procedures.", "Managed a $400K+ annual training budget and $7M+ in organizational assets."])
job("Deputy Chief, Strategic Operations and Organizational Change", "U.S. Army, Vicenza, Italy", "Aug 2018 to Apr 2019", ["Synchronized planning, training, readiness reporting and resources with senior leaders.", "Ran organization-level training and workshops, with some events over 100 people."])
job("Chief, Workforce Operations and Organizational Development", "U.S. Army, Vicenza, Italy", "Jul 2017 to Jul 2018", ["Owned daily workforce operations, training, personnel development and continuity.", "Standardized transition processes that were slowing people down."])
job("Deputy Chief, Organizational Transformation and Workforce Readiness", "U.S. Army, Vicenza, Italy", "Mar 2016 to Jun 2017", ["Stood up a new 30-person organization: roles, procedures, training and readiness systems.", "Redesigned travel and transition processes across Europe, Africa and the United States."])
job("Operations, learning and people leadership roles", "U.S. Army, United States and overseas", "2001 to 2016", ["Increased reporting output about 7x and cut processing time by more than six hours.", "Raised organizational readiness by more than 40 percentage points, to above 95%."])
S.append(Paragraph("EDUCATION AND CREDENTIALS", h))
for t in ["<b>MBA, Data Analytics and Marketing</b>, Tulane University, A.B. Freeman School of Business, 2026", "<b>BS, Business Administration</b>, Charter Oak State College, 2016", "<b>Google Cloud Certified Generative AI Leader</b>, Dec 2026", "Master Resilience Trainer, Equal Opportunity Leader, Adult Learning and Facilitation"]:
    S.append(Paragraph(t, body))
S.append(Paragraph("TOOLS", h)); S.append(Paragraph("Claude, Claude Code, Make, Airtable, Notion, GitHub, Python, LLM APIs", body))
SimpleDocTemplate(OUT, pagesize=letter, leftMargin=.7*inch, rightMargin=.7*inch, topMargin=.6*inch, bottomMargin=.55*inch, title="Electra J. Davis, MBA - Resume", author="Electra J. Davis").build(S)
print(OUT)
