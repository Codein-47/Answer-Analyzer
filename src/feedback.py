
def generate_feedback(score):
    if score >= 8: return "Excellent answer."
    if score >= 6: return "Good but can improve."
    if score >= 4: return "Average answer."
    return "Poor answer."
