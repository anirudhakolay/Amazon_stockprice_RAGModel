from langchain_ollama.llms import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate
from vectDb import retriever


model = OllamaLLM(model = "llama3.2", temperature=0.7)

template = """
You are a an expert assistant. Answer the following question on amazon data accurately:
 : {data}
question: {question}
"""
prompt = ChatPromptTemplate.from_template(template)
chain = prompt | model

result = chain.invoke({"data": [], "question": "What is the latest stock price of Amazon?"})
print("Answer:", result)

# while True:
# question = input("Enter your question about amazon data (or 'E' to Exit): ")

# result = chain.invoke({"data": [], "question": "What is the latest stock price of Amazon?"})
# print("Answer:", result)

#while True:
#    question = input("Enter your question about amazon data (or 'E' to Exit): ")
#    if question.lower() == 'e':
#        break
#    data = retriever.invoke(question)
#   result = chain.invoke({"data": data, "question": "What is the latest stock price of Amazon?"})
#   print("Answer:", result)