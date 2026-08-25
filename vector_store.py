import faiss
import numpy as np
from langchain_openai import OpenAIEmbeddings

class ContractVectorStore:
    def __init__(self):
        self.embedding_model = OpenAIEmbeddings(
            model = "text-embedding-3-small"
        )

        self.index=None
        self.chunks=[]

    def build_index(self, chunks: list[dict]):
            self.chunks=chunks

            texts = [chunk["text"] for chunk in chunks]

            embeddings = self.embedding_model.embed_documents(texts)

            embeddings = np.array(
                embeddings,
                dtype ="float32"
            )

            dimension = embeddings.shape[1]

            self.index = faiss.IndexFlatL2(dimension)

            self.index.add(embeddings)

            print(f"Stored {self.index.ntotal} chunks in FAISS")


    def search(self, query:str, k:int=3):
        query_embedding = self.embedding_model.embed_query(query)

        query_embedding = np.array(
            [query_embedding],
            dtype ="float32"
        )

        distances, indices = self.index.search(
            query_embedding,
            k
        )

        results = []

        for index in indices[0]:
            if index == -1:
                continue

            results.append(self.chunks[index])


        return results

