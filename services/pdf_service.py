from pypdf import PdfReader

def procitaj_pdf(pdf_file):
    reader = PdfReader(pdf_file)

    tekst = ""

    for page in reader.pages:
        page_text = page.extract_text()

        if page_text:
            tekst += page_text + "\n"

    return tekst[:1000]