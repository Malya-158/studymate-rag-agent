from pathlib import Path

from langchain_text_splitters import RecursiveCharacterTextSplitter
from pypdf import PdfReader


def load_chunks(folder="data"):
    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=150)
    chunks = []

    for pdf in Path(folder).glob("*.pdf"):
        for number, page in enumerate(PdfReader(pdf).pages, start=1):
            text = page.extract_text() or ""
            for piece in splitter.split_text(text):
                chunks.append({"text": piece, "source": pdf.name, "page": number})

    return chunks


if __name__ == "__main__":
    chunks = load_chunks()
    print(f"Created {len(chunks)} chunks")
    if chunks:
        print(chunks[0])