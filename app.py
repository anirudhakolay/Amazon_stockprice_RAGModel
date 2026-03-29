from fastapi import FastAPI
app = FastAPI()

@app.get("/query")
def query(q: str):
    docs = retriever.invoke(q)
    data = "\n".join([doc.page_content for doc in docs])

    result = chain.invoke({
        "data": data,
        "question": q
    })

    return {"answer": result}