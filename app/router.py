def route_query(query: str):
    q = query.lower()
    if any(w in q for w in ["price", "buy", "cost", "product"]):
        return "product_search"
    if any(w in q for w in ["refund", "return", "shipping", "policy"]):
        return "policy_search"
    return "general_chat"
