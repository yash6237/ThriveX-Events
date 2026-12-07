from flask import Flask, render_template, request, jsonify, send_file
import os
from fpdf import FPDF
import json

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['RESUMES_FOLDER'] = 'generated_resumes'

# Ensure folders exist
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
os.makedirs(app.config['RESUMES_FOLDER'], exist_ok=True)

class PDF(FPDF):
    def header(self):
        pass
    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 10, f'Page {self.page_no()}', 0, 0, 'C')

def generate_pdf(data):
    pdf = PDF()
    pdf.add_page()

    # Name
    pdf.set_font('Arial', 'B', 24)
    pdf.cell(0, 20, data['fullName'], 0, 1, 'C')

    # Contact Info
    pdf.set_font('Arial', '', 10)
    contact = f"{data['email']} | {data['phone']} | {data['location']}"
    pdf.cell(0, 5, contact, 0, 1, 'C')
    if data.get('linkedin'):
        pdf.cell(0, 5, data['linkedin'], 0, 1, 'C')

    pdf.ln(10)

    # Summary
    pdf.set_font('Arial', 'B', 14)
    pdf.cell(0, 10, 'PROFESSIONAL SUMMARY', 'B', 1)
    pdf.ln(2)
    pdf.set_font('Arial', '', 11)
    pdf.multi_cell(0, 6, data['summary'])

    pdf.ln(5)

    # Experience
    pdf.set_font('Arial', 'B', 14)
    pdf.cell(0, 10, 'EXPERIENCE', 'B', 1)
    pdf.ln(2)
    pdf.set_font('Arial', '', 11)
    pdf.multi_cell(0, 6, data['experience'])

    pdf.ln(5)

    # Education
    pdf.set_font('Arial', 'B', 14)
    pdf.cell(0, 10, 'EDUCATION', 'B', 1)
    pdf.ln(2)
    pdf.set_font('Arial', '', 11)
    pdf.multi_cell(0, 6, data['education'])

    pdf.ln(5)

    # Skills
    pdf.set_font('Arial', 'B', 14)
    pdf.cell(0, 10, 'SKILLS', 'B', 1)
    pdf.ln(2)
    pdf.set_font('Arial', '', 11)
    pdf.multi_cell(0, 6, data['skills'])

    file_path = os.path.join(app.config['RESUMES_FOLDER'], f"{data['fullName'].replace(' ', '_')}_Resume.pdf")
    pdf.output(file_path)
    return file_path

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate-resume', methods=['POST'])
def generate_resume():
    data = request.json

    # MOCK AI ENHANCEMENT
    # In a real app, you'd send this to OpenAI/Claude
    enhanced_summary = f"Highly motivated and skilled {data.get('targetJob', 'Professional')} with a strong background in their field. " + \
                       "Proven ability to deliver high-quality results and contribute to team success."

    if not data.get('summary'):
        data['summary'] = enhanced_summary

    # Store for PDF generation
    data['filename'] = f"{data['fullName'].replace(' ', '_')}_Resume.pdf"

    # Save the data temporarily (in memory or a simple file for this demo)
    with open(os.path.join(app.config['RESUMES_FOLDER'], 'last_resume.json'), 'w') as f:
        json.dump(data, f)

    return jsonify({
        "status": "success",
        "message": "Resume generated successfully!",
        "data": data
    })

@app.route('/download-pdf')
def download_pdf():
    try:
        with open(os.path.join(app.config['RESUMES_FOLDER'], 'last_resume.json'), 'r') as f:
            data = json.load(f)

        file_path = generate_pdf(data)
        return send_file(file_path, as_attachment=True)
    except Exception as e:
        return str(e), 500

if __name__ == '__main__':
    app.run(debug=True, port=5001) # Changed port just in case
