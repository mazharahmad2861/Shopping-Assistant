from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from schemas import ChatRequest
from router import route_query
from database import search_products
from rag import policy_rag
from chatbot import llm_chat

app = FastAPI()
app.mount("/static", StaticFiles(directory="app/static"), name="static")

@app.get("/")
def home():
    return HTMLResponse(open("app/static/index.html").read())

@app.post("/chat")
def chat(req: ChatRequest):
    query = req.message
    route = route_query(query)

    if route == "product_search":
        products = search_products(query)
        if not products:
            return {"answer": "No products found."}
        return {"answer": str(products)}

    if route == "policy_search":
        context = policy_rag(query)
        prompt = f"Use these policies: {context}\nUser question: {query}"
        return {"answer": llm_chat(prompt)}

    return {"answer": llm_chat(query)}
