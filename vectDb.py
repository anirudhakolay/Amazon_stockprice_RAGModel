from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma #databasetype
from langchain_core.documents import Document
import os
import pandas as pd
df = pd.read_csv('data.csv')  # Ensure you have a CSV file with Amazon data
embeddings = OllamaEmbeddings(model="mxbai-embed-large")

db_loc = "./chroma_db_amazon_rag_bot"
add_documents = not os.path.exists(db_loc)

if add_documents:
    documents = []
    ids = []
    for i, row in df.iterrows():
        document = Document(
            page_content=row['product_id']+ " " +row['product_name'], 
            metadata={"date": row["date"], "prize" : row['prize'], "discount": row['discount'], "no_of_units": row['no_of_units'], "selling_prize": row['selling_prize'], "delivery_state": row['delivery state']},
            id = str(i)
        )
        ids.append(str(i))
        documents.append(document)

vectordb = Chroma(
    collection_name="amazon_sales_data",
    persist_directory=db_loc,
    embedding_function=embeddings
)

if add_documents:
    vectordb.add_documents(documents, ids=ids)

retriever = vectordb.as_retriever(
    search_kwargs={"k": 3}
    )