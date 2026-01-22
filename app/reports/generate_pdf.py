from weasyprint import HTML
from app.utils.helpers import ensure_dir

import os

def generate_pdf(html_path, pdf_path):
    ensure_dir(os.path.dirname(pdf_path))
    HTML(html_path).write_pdf(pdf_path)
