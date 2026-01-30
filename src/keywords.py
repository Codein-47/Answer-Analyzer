
import spacy
nlp = spacy.load("en_core_web_sm")

def coverage_score(a, b):
    k1 = set(t.lemma_.lower() for t in nlp(a) if t.is_alpha)
    k2 = set(t.lemma_.lower() for t in nlp(b) if t.is_alpha)
    return round(len(k1 & k2) / max(len(k1),1) * 10, 2)
