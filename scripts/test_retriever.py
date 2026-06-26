from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)


db = Chroma(
    persist_directory="../chroma_db",
    embedding_function=embeddings
)

retriever = db.as_retriever(search_kwargs={"k":3})

query = "Battery temperature reached 60C"

docs = retriever.invoke(query)

for i, doc in enumerate(docs):
    print(f"\nResult {i+1}")
    print(doc.page_content[:500])
    print("="*60)