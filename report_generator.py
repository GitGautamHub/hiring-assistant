# report_generator.py

from fpdf import FPDF
from datetime import datetime

def generate_pdf_report(candidate_info, conversation_history, avg_sentiment):
    pdf = FPDF(orientation='P', unit='mm', format='A4')
    pdf.add_page()
    pdf.set_font('Arial', 'B', 16)
    
    # Title
    pdf.cell(0, 10, 'TalentScout Candidate Report', ln=True, align='C')
    pdf.set_font('Arial', '', 12)
    pdf.cell(0, 10, f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", ln=True, align='C')
    pdf.ln(10)

    # Candidate Information
    pdf.set_font('Arial', 'B', 14)
    pdf.cell(0, 10, '1. Candidate Information', ln=True)
    pdf.set_font('Arial', '', 12)
    for key, value in candidate_info.items():
        if value:
            if isinstance(value, list):
                value_str = ", ".join(value)
            else:
                value_str = str(value)
            pdf.cell(0, 7, f"- {key.replace('_', ' ').capitalize()}: {value_str}", ln=True)
    pdf.ln(5)

    # Sentiment Analysis
    pdf.set_font('Arial', 'B', 14)
    pdf.cell(0, 10, '2. Conversation Sentiment Analysis', ln=True)
    pdf.set_font('Arial', '', 12)
    sentiment_tone = "Neutral"
    if avg_sentiment > 0.1:
        sentiment_tone = "Positive"
    elif avg_sentiment < -0.1:
        sentiment_tone = "Negative"
        
    pdf.cell(0, 7, f"- Average Sentiment Score: {avg_sentiment:.2f}", ln=True)
    pdf.cell(0, 7, f"- Overall Tone:  {sentiment_tone}", ln=True)
    pdf.ln(5)

    pdf.set_font('Arial', 'B', 14)
    pdf.cell(0, 10, '3. Conversation History', ln=True)
    pdf.set_font('Arial', '', 10)
    for message in conversation_history:
        role = message["role"].capitalize()
        content = message["content"]
        pdf.multi_cell(0, 5, f"{role}: {content}")
        pdf.ln(2)

    pdf_output = pdf.output(dest='S').encode('latin-1')
    return pdf_output