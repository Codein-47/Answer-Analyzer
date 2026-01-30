
from src.semantic import semantic_score
from src.keywords import coverage_score
from src.grammar import grammar_score
from src.feedback import generate_feedback

def full_evaluation(a, b):
    sem = semantic_score(a, b)
    cov = coverage_score(a, b)
    gram = grammar_score(b)
    depth = min(10, len(b.split()) / 30 * 10)
    final = round(sem*0.4 + cov*0.3 + gram*0.2 + depth*0.1, 2)
    return {
        "Semantic": sem,
        "Coverage": cov,
        "Grammar": gram,
        "Depth": round(depth,2),
        "Final": final,
        "Feedback": generate_feedback(final)
    }
