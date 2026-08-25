from langchain_text_splitters import RecursiveCharacterTextSplitter


def chunk_pages(pages:list[dict])->list[dict]:

    splitter = RecursiveCharacterTextSplitter(

        chunk_size = 1000,

        chunk_overlap=200
    )

    chunks = []

    for page in pages:
        page_chunks = splitter.split_text(page["text"])

        for index, chunk_text in enumerate(page_chunks):
            chunks.append(
            {
                "text":chunk_text,
                "page":page["page"],
                "chunk_id":f"page_{page["page"]}_chunk_{index}"


            }

        )

    return chunks
                

