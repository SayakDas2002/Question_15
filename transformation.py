import re
from PyPDF2 import PdfReader

# Input PDF file path (downloaded from extract.py)
pdf_path = r"C:\Users\sayak\OneDrive\Desktop\python+pyspark_15\Sayak_Resume.pdf"

def extract_text(pdf_file):
    """Extracts raw text from a PDF using PyPDF2."""
    reader = PdfReader(pdf_file)
    text_content = []
    for page in reader.pages:
        text_content.append(page.extract_text() or "")
    return "\n".join(text_content)

def clean_text(text):
    """Basic cleaning: remove extra spaces, non-ASCII, and unwanted characters."""
    # Remove non-ASCII
    text = text.encode("ascii", errors="ignore").decode()
    # Remove multiple spaces/newlines
    text = re.sub(r"\s+", " ", text).strip()
    return text

def summarize_text(text, max_sentences=3):
    """Simple rule-based summarizer: pick first few sentences."""
    sentences = re.split(r'(?<=[.!?]) +', text)
    summary = " ".join(sentences[:max_sentences])
    return summary


    
    
    





