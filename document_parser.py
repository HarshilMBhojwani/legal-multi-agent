import fitz

def extract_pdf_pages(pdf_path: str)-> list[dict]:
    document = fitz.open(pdf_path)

    pages = []


    for page_number, page in enumerate(document, start=1):
        text = page.get_text("text")

        if text.strip():
            pages.append(
                {
                    "page":page_number,
                    "text":text

                }

            )

    document.close()

    return pages