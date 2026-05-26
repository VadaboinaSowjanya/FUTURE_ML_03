import pdfplumber
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def extract_text_from_pdf(pdf_file):

    text = ""

    with pdfplumber.open(pdf_file) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()

            if page_text:
                text += page_text + " "

    return text


def clean_text(text):

    text = text.lower()

    text = re.sub(r"[^a-zA-Z0-9 ]", " ", text)

    text = re.sub(r"\s+", " ", text)

    return text

def extract_text_from_txt(file):
    return file.read().decode("utf-8")


def calculate_similarity(resume_text, jd_text):

    tfidf = TfidfVectorizer()

    vectors = tfidf.fit_transform([resume_text, jd_text])

    score = cosine_similarity(vectors[0], vectors[1])[0][0]

    return round(score * 100, 2)