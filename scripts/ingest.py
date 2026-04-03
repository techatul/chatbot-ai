from langchain_community.document_loaders import WebBaseLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma

ALLOWED_URLS = [
    "https://demo.kishahaldiamakeup.in/",
    "https://demo.kishahaldiamakeup.in/about",
    "https://demo.kishahaldiamakeup.in/affiliate-program",
]

BLOCK_KEYWORDS = ["privacy", "terms", "login", "cart"]

def filter_urls(urls):
    filtered = []
    for url in urls:
        if any(keyword in url for keyword in BLOCK_KEYWORDS):
            continue
        filtered.append(url)
    return filtered

def run_ingestion():
    urls = filter_urls(ALLOWED_URLS)

    # Load pages
    loader = WebBaseLoader(urls, requests_kwargs={"verify": False})
    docs = loader.load()

    # Split
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100
    )
    chunks = splitter.split_documents(docs)

    # Embeddings
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

    # Store in Chroma
    db = Chroma.from_documents(
        chunks,
        embedding=embeddings,
        persist_directory="data/chroma_db"
    )

    db.persist()
    print("Ingestion completed")

# Allow manual run
if __name__ == "__main__":
    run_ingestion()