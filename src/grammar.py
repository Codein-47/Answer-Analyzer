
import spacy
nlp = spacy.load("en_core_web_sm")

def grammar_score(text):
    return round(max(0, 1 - text.count('.')/40) * 10, 2)
