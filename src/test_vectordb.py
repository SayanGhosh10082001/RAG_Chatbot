import chromadb
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

client = chromadb.PersistentClient(path="vectordb")

collection = client.get_collection("insurance_pdf")

question = input("Ask a question: ")

query_embedding = model.encode(question).tolist()

results = collection.query(
    query_embeddings=[query_embedding],
    n_results=3
)

print("\nResults:\n")

for doc, meta in zip(
    results["documents"][0],
    results["metadatas"][0]
):
    print("Text:")
    print(doc)
    print("Page:", meta["page"])
    print("Box :", meta["box"])
    print("-" * 50)