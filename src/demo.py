from src.toolkit import render,guardrail,evaluate
p=render("support_reply",question="how do I reset my password?",max_words=60,tone="friendly")
print(p);print(guardrail(p));print(evaluate("Use Settings > Security > Reset password.",required=["reset"],max_words=60))
