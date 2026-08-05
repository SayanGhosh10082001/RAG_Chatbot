from langchain_core.documents import Document
from langchain_chroma import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings

from generate_qa_dataset import qa_dataset

documents = []

for question, data in qa_dataset.items():

    documents.append(
        Document(
            page_content=question,
            metadata={
                "answer": data["answer"],
                "page": data["page"]
            }
        )
    )

print(f"Total QA pairs: {len(documents)}")

embedding_function = HuggingFaceEmbeddings(
    model_name="all-MiniLM-L6-v2"
)

vectorstore = Chroma.from_documents(
    documents=documents,
    embedding=embedding_function,
    persist_directory="vectordbqa",
    collection_name="insurance_qa"
)

print("QA dataset stored successfully in ChromaDB")