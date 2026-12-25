from chromadb.utils.embedding_functions import ONNXMiniLM_L6_V2
from langchain_core.embeddings import Embeddings

class MiniLM(Embeddings):
    def __init__(self):
        self.model = ONNXMiniLM_L6_V2()

    def embed_documents(self, texts):
        return [v.tolist() for v in self.model(texts)]

    def embed_query(self, text):
        return self.embed_documents([text])[0]