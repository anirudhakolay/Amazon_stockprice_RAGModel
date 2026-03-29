# from langchain_ollama.llms import OllamaLLM
# from langchain_core.prompts import ChatPromptTemplate
# from vectDb import retriever


# model = OllamaLLM(model = "llama3.2", temperature=0.7)

# template = """
# You are a an expert assistant. Answer the following question on amazon data accurately:
#  : {data}
# question: {question}
# """
# prompt = ChatPromptTemplate.from_template(template)
# chain = prompt | model

# result = chain.invoke({"data": [], "question": "What is the latest stock price of Amazon?"})
# print("Answer:", result)

# # while True:
# # question = input("Enter your question about amazon data (or 'E' to Exit): ")

# # result = chain.invoke({"data": [], "question": "What is the latest stock price of Amazon?"})
# # print("Answer:", result)

# #while True:
# #    question = input("Enter your question about amazon data (or 'E' to Exit): ")
# #    if question.lower() == 'e':
# #        break
# #    data = retriever.invoke(question)
# #   result = chain.invoke({"data": data, "question": "What is the latest stock price of Amazon?"})
# #   print("Answer:", result)


from langchain_ollama.llms import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate
from vectDb import retriever
import pandas as pd
import yfinance as yf

df = pd.read_csv("data.csv")

model = OllamaLLM(model="llama3.2", temperature=0.3)

template = """
You are an expert assistant. Answer ONLY from the provided data.

Context:
{data}

Question:
{question}

Answer clearly and accurately.
"""

prompt = ChatPromptTemplate.from_template(template)
chain = prompt | model

while True:
    question = input("\nEnter your question (or 'E' to exit): ")

    if question.lower() == 'e':
        break

    # 🔥 1. REAL-TIME QUERY (stock)
    if "stock price" in question.lower():
        stock = yf.Ticker("AMZN")
        price = stock.history(period="1d")["Close"].iloc[-1]
        print(f"\nAnswer: Current Amazon stock price is {price}")
        continue

    # 🔥 2. PANDAS ANALYTICS (structured queries)
    if "highest selling price" in question.lower():
        max_price = df["selling_prize"].max()
        product = df[df["selling_prize"] == max_price]["product_name"].values[0]
        print(f"\nAnswer: {product} has highest selling price: ₹{max_price}")
        continue

    if "total revenue" in question.lower():
        revenue = (df["selling_prize"] * df["no_of_units"]).sum()
        print(f"\nAnswer: Total revenue is ₹{revenue}")
        continue

    # 🔥 3. RAG (fallback)
    docs = retriever.invoke(question)
    data = "\n".join([doc.page_content for doc in docs])

    result = chain.invoke({
        "data": data,
        "question": question
    })

    print("\nAnswer:", result)