
from rag import search_runbooks


def run_runbook_agent(incident):
    query = incident["message"]

    results = search_runbooks(query, top_k=2)

    if not results or results[0]["score"] <= 0:
        return {
            "matched_runbook": None,
            "similarity_score": 0,
            "content": "No relevant runbook found."
        }

    best_match = results[0]

    return {
        "matched_runbook": best_match["source"],
        "similarity_score": round(best_match["score"], 4),
        "content": best_match["content"]
    }
