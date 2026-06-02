import os
from io import BytesIO
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
from reportlab.pdfgen import canvas

class NumberedCanvas(canvas.Canvas):
    """Custom canvas to compute total page count dynamically and print footers."""
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_number(num_pages)
            super().showPage()
        super().save()

    def draw_page_number(self, page_count):
        # We don't draw footer on page 1 (cover)
        if self._pageNumber == 1:
            return
            
        self.saveState()
        self.setFont("Helvetica", 9)
        self.setFillColor(colors.HexColor("#555555"))
        
        # Draw header rule and text
        self.setStrokeColor(colors.HexColor("#E0E0E0"))
        self.setLineWidth(0.5)
        self.line(54, 738, 558, 738)
        self.drawString(54, 744, "BoardRoomAI — Executive Briefing Report")
        
        # Draw footer rule and page number
        self.line(54, 54, 558, 54)
        page_str = f"Page {self._pageNumber} of {page_count}"
        self.drawRightString(558, 40, page_str)
        self.drawString(54, 40, "CONFIDENTIAL — FOR INTERNAL USE ONLY")
        self.restoreState()

def generate_pdf_report(session_data):
    """
    Generates a beautifully typeset PDF report in memory using ReportLab.
    Returns a BytesIO stream containing the PDF binary data.
    """
    buffer = BytesIO()
    
    # Page setup - letter size with 0.75-inch (54 points) margins
    doc = SimpleDocTemplate(
        buffer,
        pagesize=letter,
        leftMargin=54,
        rightMargin=54,
        topMargin=72,
        bottomMargin=72
    )
    
    # Styling
    styles = getSampleStyleSheet()
    
    # Create unique styles to avoid overwriting defaults
    title_style = ParagraphStyle(
        'CoverTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=32,
        leading=38,
        textColor=colors.HexColor("#0F1419"),
        alignment=TA_CENTER
    )
    
    subtitle_style = ParagraphStyle(
        'CoverSubtitle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=14,
        leading=18,
        textColor=colors.HexColor("#555555"),
        alignment=TA_CENTER
    )
    
    h1_style = ParagraphStyle(
        'Header1',
        parent=styles['Heading1'],
        fontName='Helvetica-Bold',
        fontSize=18,
        leading=22,
        textColor=colors.HexColor("#0F1419"),
        spaceBefore=15,
        spaceAfter=10,
        keepWithNext=True
    )
    
    h2_style = ParagraphStyle(
        'Header2',
        parent=styles['Heading2'],
        fontName='Helvetica-Bold',
        fontSize=13,
        leading=16,
        textColor=colors.HexColor("#1A365D"),
        spaceBefore=10,
        spaceAfter=6,
        keepWithNext=True
    )
    
    body_style = ParagraphStyle(
        'BodyTextCustom',
        parent=styles['BodyText'],
        fontName='Helvetica',
        fontSize=10,
        leading=14,
        textColor=colors.HexColor("#2D3748")
    )
    
    bold_body_style = ParagraphStyle(
        'BoldBodyTextCustom',
        parent=body_style,
        fontName='Helvetica-Bold'
    )
    
    meta_label_style = ParagraphStyle(
        'MetaLabel',
        parent=body_style,
        fontName='Helvetica-Bold',
        textColor=colors.HexColor("#1A365D")
    )
    
    rec_box_style = ParagraphStyle(
        'RecBox',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=16,
        leading=20,
        alignment=TA_CENTER
    )
    
    agent_name_style = ParagraphStyle(
        'AgentName',
        parent=body_style,
        fontName='Helvetica-Bold',
        textColor=colors.HexColor("#0F1419")
    )
    
    story = []
    
    # ------------------ COVER PAGE ------------------
    story.append(Spacer(1, 100))
    # Title
    story.append(Paragraph("🏢 BOARDROOM AI", title_style))
    story.append(Spacer(1, 12))
    story.append(Paragraph("Virtual Board of Directors Simulation Report", subtitle_style))
    story.append(Spacer(1, 40))
    
    # Decorative colored line
    dec_table = Table([[""]], colWidths=[504], rowHeights=[4])
    dec_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#00D4FF")),
        ('TOPPADDING', (0,0), (-1,-1), 0),
        ('BOTTOMPADDING', (0,0), (-1,-1), 0),
    ]))
    story.append(dec_table)
    story.append(Spacer(1, 50))
    
    # Metadata block
    company = session_data.get("company", "Unknown Company")
    market = session_data.get("market", "Target Market")
    budget = session_data.get("budget", 0)
    timeline = session_data.get("timeline", "Timeline")
    question = session_data.get("question", "Strategic Question")
    decision = session_data.get("ceo_decision", "DELAY ENTRY")
    confidence = session_data.get("ceo_confidence", 80)
    
    meta_data = [
        [Paragraph("Company Name:", meta_label_style), Paragraph(company, body_style)],
        [Paragraph("Target Market:", meta_label_style), Paragraph(market, body_style)],
        [Paragraph("Capital Investment:", meta_label_style), Paragraph(f"${budget}M USD", body_style)],
        [Paragraph("Target Timeline:", meta_label_style), Paragraph(timeline, body_style)],
        [Paragraph("Strategic Question:", meta_label_style), Paragraph(question, body_style)],
    ]
    
    meta_table = Table(meta_data, colWidths=[130, 374])
    meta_table.setStyle(TableStyle([
        ('ALIGN', (0,0), (-1,-1), 'LEFT'),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 10),
        ('LINEBELOW', (0,0), (-1,-1), 0.5, colors.HexColor("#E2E8F0")),
    ]))
    story.append(meta_table)
    
    story.append(Spacer(1, 80))
    story.append(Paragraph("This report compiles simulated research, competitive, operations, legal, risk, and financial advice. The final recommendation is computed by a virtual chief executive synthesis agent using the Groq Llama-3.1 model architecture.", ParagraphStyle('CoverNote', parent=body_style, fontName='Helvetica-Oblique', fontSize=8, leading=11, alignment=TA_CENTER, textColor=colors.HexColor("#718096"))))
    
    story.append(PageBreak())
    
    # ------------------ SECTION 1: EXEC SUMMARY ------------------
    story.append(Paragraph("Executive Summary", h1_style))
    story.append(Spacer(1, 10))
    
    # Large colored Decision Callout Card
    dec_color = colors.HexColor("#00FF88")  # Green for ENTER
    text_color = colors.HexColor("#1C7A4D")
    
    if "REJECT" in decision:
        dec_color = colors.HexColor("#FF6B6B")
        text_color = colors.HexColor("#9B2C2C")
    elif "DELAY" in decision:
        dec_color = colors.HexColor("#FFB800")
        text_color = colors.HexColor("#9C6500")
        
    dec_p = Paragraph(f"FINAL VIRTUAL BOARD DECISION: {decision}<br/><font size=11>CONFIDENCE: {confidence}%</font>", rec_box_style)
    
    dec_card = Table([[dec_p]], colWidths=[504])
    dec_card.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), dec_color),
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('TOPPADDING', (0,0), (-1,-1), 15),
        ('BOTTOMPADDING', (0,0), (-1,-1), 15),
        ('BOX', (0,0), (-1,-1), 1.5, text_color),
    ]))
    story.append(dec_card)
    story.append(Spacer(1, 15))
    
    story.append(Paragraph("CEO Decision Rationale:", h2_style))
    story.append(Paragraph(session_data.get("ceo_rationale", "No rationale specified."), body_style))
    story.append(Spacer(1, 20))
    
    # ------------------ SECTION 2: CONSENSUS METRICS ------------------
    story.append(Paragraph("Consensus Engine Analytics", h1_style))
    story.append(Spacer(1, 10))
    
    metrics = session_data.get("consensus_metrics", {})
    
    metric_data = [
        [
            Paragraph("Opportunity Index", bold_body_style), 
            Paragraph(f"{metrics.get('opportunity_score', 0)}%", bold_body_style),
            Paragraph("Measures target addressable market capacity, growth metrics, and gaps inside the competitor environment.", body_style)
        ],
        [
            Paragraph("Risk Mitigation Index", bold_body_style), 
            Paragraph(f"{metrics.get('risk_mitigation_score', 0)}%", bold_body_style),
            Paragraph("Measures regulatory safety, compliance barriers, currency, and operational threats. A higher score represents lower risk.", body_style)
        ],
        [
            Paragraph("Market Readiness Index", bold_body_style), 
            Paragraph(f"{metrics.get('market_readiness', 0)}%", bold_body_style),
            Paragraph("Measures immediate product-market fit, competitor friction, and operational setup timelines.", body_style)
        ],
        [
            Paragraph("Financial Feasibility Index", bold_body_style), 
            Paragraph(f"{metrics.get('financial_feasibility', 0)}%", bold_body_style),
            Paragraph("Measures return on capital, break-even period, asset cost requirements, and scaling cost margins.", body_style)
        ],
    ]
    
    metric_table = Table(metric_data, colWidths=[130, 50, 324])
    metric_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#F8FAFC")),
        ('ALIGN', (0,0), (-1,-1), 'LEFT'),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('TOPPADDING', (0,0), (-1,-1), 8),
        ('BOTTOMPADDING', (0,0), (-1,-1), 8),
        ('LINEBELOW', (0,0), (-1,-1), 0.5, colors.HexColor("#E2E8F0")),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#CBD5E1")),
    ]))
    story.append(metric_table)
    
    story.append(Spacer(1, 20))
    story.append(PageBreak())
    
    # ------------------ SECTION 3: DETAILED BOARD AUDITS ------------------
    story.append(Paragraph("Specialized Board Member Appraisals", h1_style))
    story.append(Spacer(1, 10))
    
    # We display each of the 6 core reports in a clean card layout
    for report_item in session_data.get("transcript", []):
        agent_id = report_item.get("agent_id")
        if agent_id == "CEO":
            continue # Already featured CEO
            
        agent_name = report_item.get("name", "Board Member")
        icon = report_item.get("icon", "🔵")
        vote = report_item.get("recommendation", "MAYBE")
        conf = report_item.get("confidence", 70)
        analysis = report_item.get("analysis", "")
        speech = report_item.get("dialogue", "")
        
        # Color coding votes
        vote_color = "#4A5568"
        if vote == "YES":
            vote_color = "#2F855A" # Forest green
        elif vote == "NO":
            vote_color = "#9B2C2C" # Crimson red
        elif vote == "MAYBE":
            vote_color = "#B7791F" # Dark gold
            
        card_content = [
            [
                Paragraph(f"{icon} {agent_name}", agent_name_style), 
                Paragraph(f"<font color='{vote_color}'><b>VOTE: {vote}</b></font> | Confidence: {conf}%", ParagraphStyle('VoteInfo', parent=body_style, alignment=TA_RIGHT))
            ],
            [
                Paragraph(f"<b>Verbatim Executive Statement:</b><br/><i>\"{speech}\"</i>", ParagraphStyle('SpeechText', parent=body_style, fontSize=9.5, leading=13)),
                ""
            ],
            [
                Paragraph(f"<b>Technical Domain Appraisal:</b><br/>{analysis}", body_style),
                ""
            ]
        ]
        
        card_table = Table(card_content, colWidths=[250, 254])
        card_table.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#F8FAFC")),
            ('SPAN', (0,1), (1,1)), # Span statement across both columns
            ('SPAN', (0,2), (1,2)), # Span analysis across both columns
            ('VALIGN', (0,0), (-1,-1), 'TOP'),
            ('TOPPADDING', (0,0), (-1,-1), 8),
            ('BOTTOMPADDING', (0,0), (-1,-1), 8),
            ('LEFTPADDING', (0,0), (-1,-1), 12),
            ('RIGHTPADDING', (0,0), (-1,-1), 12),
            ('LINEBELOW', (0,0), (1,0), 0.5, colors.HexColor("#E2E8F0")),
            ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#CBD5E1")),
        ]))
        
        story.append(KeepTogether([
            card_table,
            Spacer(1, 15)
        ]))
        
    # Build Document using NumberedCanvas
    doc.build(story, canvasmaker=NumberedCanvas)
    
    # Get byte values and return
    pdf_data = buffer.getvalue()
    buffer.close()
    return pdf_data
