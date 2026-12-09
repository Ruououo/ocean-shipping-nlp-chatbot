import nltk
import spacy
from transformers import pipeline
from nltk.tokenize import word_tokenize

nlp = spacy.load("en_core_web_sm")
sentiment_analyzer = pipeline("sentiment-analysis", model="distilbert/distilbert-base-uncased-finetuned-sst-2-english")

knowledge_base = {
    "vessel delay": "Check the latest vessel schedule and updated ETA. Contact customer service for further information.",
    "container tracking": "Use your container number or bill of lading number to check the latest shipment status.",
    "booking support": "Provide your booking number and shipment details to the booking department.",
    "bill of lading": "Contact the documentation department to verify or amend your bill of lading.",
    "demurrage": "Review the applicable free time, terminal availability, and demurrage charges.",
    "detention": "Check the equipment return deadline and applicable detention charges.",
    "cargo release": "Verify documentation, payment status, and applicable cargo release requirements."
}

# Function to retrieve a solution based on the given issue
def get_solution(issue):
    return knowledge_base.get(issue, "No solution found for this shipping inquiry.")

def troubleshoot(query):
    query = query.lower()
    if "delay" in query or "congestion" in query:
        return get_solution("vessel delay")
    elif "tracking" in query or "track" in query:
        return get_solution("container tracking")
    elif "booking" in query:
        return get_solution("booking support")
    elif "bill of lading" in query or "b/l" in query:
        return get_solution("bill of lading")
    elif "demurrage" in query:
        return get_solution("demurrage")
    elif "detention" in query:
        return get_solution("detention")
    elif "release" in query:
        return get_solution("cargo release")
    else:
        return "Can you provide your booking number, container number, or more details about your shipping inquiry?"


def analyze(query):
    tokens = word_tokenize(query)
    doc = nlp(query)
    response = troubleshoot(query)
    intent = next((key for key, value in knowledge_base.items() if value == response), "unknown")
    return {"response": response, "intent": intent, "tokens": tokens, "pos": nltk.pos_tag(tokens), "entities": [{"text": e.text, "label": e.label_} for e in doc.ents], "sentiment": sentiment_analyzer(query, truncation=True)[0]}
