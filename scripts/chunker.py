from langchain_text_splitters import RecursiveCharacterTextSplitter
from pathlib import Path
from langchain_community.document_loaders import DirectoryLoader, PyPDFLoader, CSVLoader

BASE_DIR = Path(__file__).resolve().parent.parent

pdf_loader = DirectoryLoader(
    str(BASE_DIR / "data"),
    glob="**/*.pdf",
    loader_cls=PyPDFLoader
)

csv_loader = DirectoryLoader(
    str(BASE_DIR / "data" / "incident_reports"),
    glob="*.csv",
    loader_cls=CSVLoader
)

docs = pdf_loader.load() + csv_loader.load()

splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
)

chunks = splitter.split_documents(docs)

print("Total chunks:", len(chunks))
print(chunks[0].page_content[:500])