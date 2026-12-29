from sentence_transformers import SentenceTransformer



class SemanticSearch:
    def __init__(self):
        self.model_name = "all-MiniLM-L6-v2"
        self.model = SentenceTransformer("all-MiniLM-L6-v2")

    def generate_embedding(self, text):
        if not text: raise ValueError
        embeddings = self.model.encode([text])
        return embeddings[0]


def verify_model():
    s = SemanticSearch()
    print(f"Model loaded: {s.model_name}")
    print(f"Max sequence length: {s.model.max_seq_length}")

def embed_text(text):
    s = SemanticSearch()
    embedding  = s.generate_embedding(text)
    print(f"Text: {text}")
    print(f"First 3 dimensions: {embedding[:3]}")
    print(f"Dimensions: {embedding.shape[0]}")
