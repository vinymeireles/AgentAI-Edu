# edu_utils.py
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer
)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from datetime import datetime
import os, re

def load_markdown(file_path):
    try:
        if os.path.exists(file_path):
            with open(file_path, "r", encoding="utf-8") as f:
                return f.read()
        return ""
    except Exception as e:
        print(f"[ERRO] {e}")
        return ""

def save_markdown(file_path, content):
    try:
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(content)
        return True
    except Exception as e:
        print(f"[ERRO] {e}")
        return False

def convert_md_to_pdf(md_path, pdf_path):
    try:
        if not os.path.exists(md_path):
            print(f"[ERRO] Arquivo não encontrado: {md_path}")
            return False

        with open(md_path, "r", encoding="utf-8") as f:
            lines = f.readlines()

        pdfmetrics.registerFont(UnicodeCIDFont('HeiseiMin-W3'))

        doc = SimpleDocTemplate(
            pdf_path,
            pagesize=A4,
            rightMargin=50,
            leftMargin=50,
            topMargin=80,
            bottomMargin=60
        )

        styles = getSampleStyleSheet()
        normal = ParagraphStyle('Normal', parent=styles['Normal'], fontName='HeiseiMin-W3', fontSize=11, leading=16)
        h1 = ParagraphStyle('Heading1', fontName='HeiseiMin-W3', textColor=colors.HexColor("#1a5566"), fontSize=18, spaceAfter=12)
        h2 = ParagraphStyle('Heading2', fontName='HeiseiMin-W3', textColor=colors.HexColor("#0b7285"), fontSize=14, spaceAfter=8)
        h3 = ParagraphStyle('Heading3', fontName='HeiseiMin-W3', textColor=colors.HexColor("#1089a3"), fontSize=12, spaceAfter=6)
        bullet = ParagraphStyle('Bullet', parent=styles['Normal'], fontName='HeiseiMin-W3', fontSize=11, leftIndent=20, leading=14)
        subbullet = ParagraphStyle('SubBullet', parent=styles['Normal'], fontName='HeiseiMin-W3', fontSize=10, leftIndent=40, leading=13)
        gray = ParagraphStyle('GrayText', fontName='HeiseiMin-W3', textColor=colors.gray, fontSize=9, alignment=TA_CENTER)

        story = []

        def header_footer(canvas, doc):
            canvas.saveState()
            width, height = A4
            logo_path = os.path.join("Img", "logoAI.png")
            if os.path.exists(logo_path):
                try:
                    canvas.drawImage(logo_path, 40, height - 70, width=60, height=60, mask='auto')
                except: pass
            canvas.setFont("Helvetica-Bold", 12)
            canvas.setFillColor(colors.HexColor("#1a5566"))
            canvas.drawString(120, height - 40, "AgentAI Edu - Plano de Estudos")
            canvas.setFont("Helvetica", 9)
            canvas.setFillColor(colors.black)
            data_str = datetime.now().strftime("%d/%m/%Y - %H:%M")
            canvas.drawRightString(width - 50, height - 40, f"Gerado em: {data_str}")
            canvas.setFont("Helvetica-Oblique", 8)
            canvas.setFillColor(colors.gray)
            canvas.drawCentredString(width / 2, 30, f"Página {doc.page} • AgentAI Edu © {datetime.now().year}")
            canvas.restoreState()

        for raw_line in lines:
            line = raw_line.rstrip()
            line = re.sub(r"\*\*(.*?)\*\*", r"<b>\1</b>", line)
            line = re.sub(r"_(.*?)_", r"<i>\1</i>", line)

            if not line:
                story.append(Spacer(1, 8))
                continue

            if line.startswith("# "):
                story.append(Paragraph(line[2:], h1))
            elif line.startswith("## "):
                story.append(Paragraph(line[3:], h2))
            elif line.startswith("### "):
                story.append(Paragraph(line[4:], h3))
            elif re.match(r"^\s*-\s+", line) or re.match(r"^\s*\*\s+", line):
                indent_level = len(line) - len(line.lstrip())
                content = line.strip("-* ").strip()
                style = bullet if indent_level < 4 else subbullet
                story.append(Paragraph(f"• {content}", style))
            else:
                # pequenas limpezas de latex/escape
                line = re.sub(r"\\\\\[|\\\\\]", "", line)
                line = re.sub(r"\\\\\(|\\\\\)", "", line)
                line = re.sub(r"\\\\text\{(.*?)\}", r"\1", line)
                line = re.sub(r"\\times", "×", line)
                line = re.sub(r"\\frac\{(.*?)\}\{(.*?)\}", r"(\1 / \2)", line)
                line = re.sub(r"\\", "", line)
                story.append(Paragraph(line, normal))

        story.append(Spacer(1, 20))
        story.append(Paragraph("🧠 Relatório gerado automaticamente pelo AgentAI Edu", gray))

        doc.build(story, onFirstPage=header_footer, onLaterPages=header_footer)
        print(f"[OK] PDF gerado: {pdf_path}")
        return True

    except Exception as e:
        print(f"[ERRO] {e}")
        return False

def file_exists(path):
    return os.path.exists(path) and os.path.getsize(path) > 0
