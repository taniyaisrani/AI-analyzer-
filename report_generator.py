from fpdf import FPDF

def create_pdf(
        score,
        ats_score,
        skills):

    pdf = FPDF()

    pdf.add_page()

    pdf.set_font(
        "Arial",
        size=12
    )

    pdf.cell(
        200,
        10,
        txt="AI Resume Analysis Report",
        ln=True
    )

    pdf.cell(
        200,
        10,
        txt=f"Match Score: {score}%",
        ln=True
    )

    pdf.cell(
        200,
        10,
        txt=f"ATS Score: {ats_score}%",
        ln=True
    )

    pdf.cell(
        200,
        10,
        txt=f"Skills: {', '.join(skills)}",
        ln=True
    )

    filename = "resume_report.pdf"

    pdf.output(filename)

    return filename