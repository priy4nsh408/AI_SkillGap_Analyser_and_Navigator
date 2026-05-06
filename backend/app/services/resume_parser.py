from backend.app.utils.pdf_loader import load_pdf_text
from backend.app.utils.text_cleaner import clean_text


def parse_resume(resume_path: str):
    text = load_pdf_text(resume_path)

    cleaned_text = clean_text(text)

    return cleaned_text