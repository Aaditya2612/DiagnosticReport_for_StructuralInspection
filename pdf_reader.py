import pdfplumber


def extract_text(pdf_file):

    text = ""

    with pdfplumber.open(pdf_file) as pdf:

        # only read first 5 pages
        pages_to_read = min(5, len(pdf.pages))

        for i in range(pages_to_read):

            page = pdf.pages[i]

            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

    return text
