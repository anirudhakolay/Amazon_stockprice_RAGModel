
# if add_documents:
#     documents = []
#     ids = []
#     for i, row in df.iterrows():
#         document = Document(
#             page_content=row['product_id']+ " " +row['product_name'], 
#             metadata={"date": row["date"], "prize" : row['prize'], "discount": row['discount'], "no_of_units": row['no_of_units'], "selling_prize": row['selling_prize'], "delivery_state": row['delivery state']},
#             id = str(i)
#         )
#         ids.append(str(i))
#         documents.append(document)

# vectordb = Chroma(
#     collection_name="amazon_sales_data",
#     persist_directory=db_loc,
#     embedding_function=embeddings
# )

# if add_documents:
#     vectordb.add_documents(documents, ids=ids)

# retriever = vectordb.as_retriever(
#     search_kwargs={"k": 3}
#     )
from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document
import os
import pandas as pd
from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document
import os
import pandas as pd
import time
import shutil

# Load data
df = pd.read_csv("data.csv")

# Embeddings
embeddings = OllamaEmbeddings(model="mxbai-embed-large")

# Paths
db_loc = "./chroma_db_amazon_rag_bot"
csv_path = "data.csv"
timestamp_file = "db_timestamp.txt"

# Check update condition
csv_modified = os.path.getmtime(csv_path)
db_exists = os.path.exists(db_loc)

if os.path.exists(timestamp_file):
    with open(timestamp_file, "r") as f:
        last_db_time = float(f.read())
else:
    last_db_time = 0

needs_update = (not db_exists) or (csv_modified > last_db_time)

# Create documents
documents = []
ids = []

for i, row in df.iterrows():
    doc = Document(
        page_content=f"""
        Date: {row['date']}
        Order ID: {row['order_id']}
        Product ID: {row['product_id']}
        Product Name: {row['product_name']}
        Price: {row['prize']}
        Discount: {row['discount']}
        Units Sold: {row['no_of_units']}
        Selling Price: {row['selling_prize']}
        State: {row['delivery state']}
        """,
        metadata={
            "date": row["date"],
            "state": row["delivery state"]
        },
        id=str(i)
    )
    documents.append(doc)
    ids.append(str(i))

# 🔥 Update DB if needed
if needs_update:
    print("🔄 Updating vector DB...")

    if db_exists:
        shutil.rmtree(db_loc)

    vectordb = Chroma(
        collection_name="amazon_sales_data",
        persist_directory=db_loc,
        embedding_function=embeddings
    )

    vectordb.add_documents(documents, ids=ids)

    # Save timestamp
    with open(timestamp_file, "w") as f:
        f.write(str(time.time()))

else:
    print("✅ Using existing DB")

    vectordb = Chroma(
        collection_name="amazon_sales_data",
        persist_directory=db_loc,
        embedding_function=embeddings
    )

# Retriever (AFTER DB is ready)
retriever = vectordb.as_retriever(
    search_type="mmr",  # 🔥 better retrieval
    search_kwargs={"k": 5}
)