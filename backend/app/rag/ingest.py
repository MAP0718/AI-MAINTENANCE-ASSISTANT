from pathlib import Path
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma


embeddings=HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

store=Chroma(
    collection_name="maintenance",
    embedding_function=embeddings,
    persist_directory="chroma_db"
)

def ingest():
    splitter=RecursiveCharacterTextSplitter(chunk_size=500,chunk_overlap=50)
    texts,sources=[],[]

    for path in Path("data").glob("*.txt"):
        content=path.read_text(encoding="utf-8")
        title = content.splitlines()[0]
        for chunk in splitter.split_text(content):
            if not chunk.startswith(title):
                chunk = f"{title}\n{chunk}"      
            texts.append(chunk)
            sources.append({"source": path.name})
        
    store.reset_collection()
    store.add_texts(texts,metadatas=sources)
    print(f"stored {len(texts)} chunks")

if(__name__=="__main__"):
    ingest()