from dotenv import load_dotenv
from google import genai

from search import build_index

load_dotenv()


def answer(question, collection, client):
    results = collection.query(query_texts=[question], n_results=4)
    context = "\n\n".join(
        f"[{info['source']}, page {info['page']}]\n{text}"
        for text, info in zip(results["documents"][0], results["metadatas"][0])
    )
    prompt = (
        "Answer using only the notes below. Cite the file and page after each point. "
        "If the answer is not in the notes, say so.\n\n"
        f"NOTES:\n{context}\n\nQUESTION: {question}"
    )
    response = client.models.generate_content(model="gemini-3.6-flash", contents=prompt)
    return response.text


if __name__ == "__main__":
    collection = build_index()
    client = genai.Client()
    print(answer(input("Ask a question: "), collection, client))