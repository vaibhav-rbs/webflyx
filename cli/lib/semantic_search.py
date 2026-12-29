from sentence_transformers import SentenceTransformer



class SemanticSearch:
    def __init__(self):
        self.model_name = "all-MiniLM-L6-v2"
        self.model = SentenceTransformer("all-MiniLM-L6-v2")

def verify_model():
    s = SemanticSearch()
    print(f"Model loaded: {s.model_name}")
    print(f"Max sequence length: {s.model.max_seq_length}")