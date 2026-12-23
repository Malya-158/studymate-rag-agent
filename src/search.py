import chromadb

from loader import load_chunks


def build_index():
    chunks = load_chunks()
    collection = chromadb.Client().get_or_create_collection("notes")
    collection.add(
        ids=[str(i) for i in range(len(chunks))],
        documents=[c["text"] for c in chunks],
        metadatas=[{"source": c["source"], "page": c["page"]} for c in chunks],
    )
    return collection


if __name__ == "__main__":
    collection = build_index()
    question = input("Ask a question: ")
    results = collection.query(query_texts=[question], n_results=3)

    for text, info in zip(results["documents"][0], results["metadatas"][0]):
        print(f"\n--- {info['source']}, page {info['page']} ---")
        print(text[:300])