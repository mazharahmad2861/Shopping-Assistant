from vectorstore import PolicyVectorStore
policy_store = PolicyVectorStore()

def policy_rag(query: str):
    return policy_store.search(query)
