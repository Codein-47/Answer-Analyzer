
from sentence_transformers import SentenceTransformer, util
model = SentenceTransformer("distilbert-base-nli-stsb-mean-tokens")

def semantic_score(a, b):
    e1 = model.encode(a, convert_to_tensor=True)
    e2 = model.encode(b, convert_to_tensor=True)
    return round(float(util.cos_sim(e1, e2)) * 10, 2)
