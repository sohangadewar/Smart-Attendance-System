import pdfplumber

PDF_PATH = "MR DU-CSE DS.pdf"

with pdfplumber.open(PDF_PATH) as pdf:
    for i, page in enumerate(pdf.pages):
        print(f"\n========== PAGE {i+1} ==========\n")

        text = page.extract_text()

        if text:
            print(text)
        else:
            print("No text found on this page.")