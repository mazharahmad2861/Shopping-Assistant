import numpy as np
import faiss
from openai import OpenAI
from config import OPENAI_API_KEY, EMBED_MODEL

client = OpenAI(api_key=OPENAI_API_KEY)

class PolicyVectorStore:
    def __init__(self, policy_file="data/policies.txt"):
        self.texts = open(policy_file).read().split("\n")
        self._build()

    def embed(self, text):
        res = client.embeddings.create(
            model=EMBED_MODEL,
            input=text
        )
        return np.array(res.data[0].embedding).astype("float32")

    def _build(self):
        self.embeddings = np.array([self.embed(t) for t in self.texts])
        dim = self.embeddings.shape[1]
        self.index = faiss.IndexFlatL2(dim)
        self.index.add(self.embeddings)

    def search(self, query, top_k=3):
        q_emb = self.embed(query).reshape(1, -1)
        scores, ids = self.index.search(q_emb, top_k)
        return [self.texts[i] for i in ids[0]]
