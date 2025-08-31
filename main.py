import re
import ast

def classify_question(question: str) -> str:
    q = question.lower()

    # Math classification
    if re.search(r"[\d\+\-\*/\^=]", q):
        return "math"
    # Factual classification
    elif q.startswith(("what", "when", "where", "who", "how many")):
        return "factual"
    # Opinion classification
    elif any(word in q for word in ["do you think", "should", "best", "worst", "prefer"]):
        return "opinion"
    else:
        return "factual"  # default fallback

def answer_question(question: str) -> str:
    category = classify_question(question)

    if category == "math":
        try:
            # Safe math evaluation
            node = ast.parse(question, mode='eval')
            result = eval(compile(node, "<string>", "eval"))
            return f"[Math Answer] The result is {result}"
        except Exception:
            return "[Math Answer] Sorry, I could not evaluate that expression."
    
    elif category == "factual":
        return "[Factual Answer] That’s a fact-based question. (Example: Paris is the capital of France.)"
    
    elif category == "opinion":
        return "[Opinion Answer] That’s subjective. In my view, it depends on personal preference."
    
    return "Sorry, I could not classify your question."

if __name__ == "__main__":
    user_q = input("Enter your question: ")
    print(answer_question(user_q))
