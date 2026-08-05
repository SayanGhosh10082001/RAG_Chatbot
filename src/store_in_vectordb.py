import json

from langchain_core.documents import Document
from langchain_chroma import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings

# Load chunked data
with open(
    "data/extracted_text/chunked_ocr.json",
    "r",
    encoding="utf-8"
) as f:
    records = json.load(f)

documents = []

for record in records:

    documents.append(
        Document(
            page_content=record["text"],
            metadata={
                "page": record["page"],
                "chunk_id": record["chunk_id"]
            }
        )
    )

print(f"Total chunks: {len(documents)}")

embedding_function = HuggingFaceEmbeddings(
    model_name="all-MiniLM-L6-v2"
)

# Recreate vector database
vectorstore = Chroma.from_documents(
    documents=documents,
    embedding=embedding_function,
    persist_directory="vectordb",
    collection_name="insurance_pdf"
)

print("Chunked data stored successfully in ChromaDB")