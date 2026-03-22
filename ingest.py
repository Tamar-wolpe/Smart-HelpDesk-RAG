import os
from llama_index.core import VectorStoreIndex, SimpleDirectoryReader, StorageContext
from llama_index.vector_stores.pinecone import PineconeVectorStore
from llama_index.embeddings.cohere import CohereEmbedding
# from pinecone import Pinecone
from dotenv import load_dotenv 


import ssl
# השורה הזו אומרת לפייתון לא לבדוק את תעודת ה-SSL - פתרון קלאסי לנטפרי
ssl._create_default_https_context = ssl._create_unverified_context
# בנוסף, לפעמים צריך להגדיר שחבילות מסוימות לא יבדקו תעודות
os.environ['CURL_CA_BUNDLE'] = ""
os.environ['PYTHONHTTPSVERIFY'] = '0'


# 1. הגדרת מפתחות - כאן תדביקי את המפתחות שלך

load_dotenv()
os.environ["COHERE_API_KEY"] = os.getenv("COHERE_API_KEY")
# PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")

# 2. חיבור ל-Pinecone
# pc = Pinecone(api_key=PINECONE_API_KEY)
# pinecone_index = pc.Index("helpdesk-rag")


# הגדרת המפתח במשתנה (תוודאי שהמפתח האמיתי שלך כאן)

my_cohere_key = os.getenv("COHERE_API_KEY")


# 3. הגדרת מודל ה-Embedding של Cohere
embed_model = CohereEmbedding(
    api_key=my_cohere_key, 
    model_name="embed-english-v3.0", # או המודל הרב-לשוני אם תרצי
    input_type="search_document"
)


# 4. טעינת הקבצים מתיקיית ה-data
# ודאי שיצרת תיקייה בשם data ושמת בה את קבצי ה-md
print("📂 טוען מסמכים מתיקיית data...")
documents = SimpleDirectoryReader("./data").load_data()

index = VectorStoreIndex.from_documents(
    documents, 
    embed_model=embed_model
)
index.storage_context.persist(persist_dir="./storage")


# 5. הגדרת ה-Vector Store וקישור ל-LlamaIndex
# vector_store = PineconeVectorStore(pinecone_index=pinecone_index)
# storage_context = StorageContext.from_defaults(vector_store=vector_store)

# 6. יצירת האינדקס (זה השלב שבו הקבצים הופכים לווקטורים ונשלחים ל-Pinecone)
# index = VectorStoreIndex.from_documents(
#     documents, 
#     storage_context=storage_context,
#     embed_model=embed_model
# )

# print("✅ המידע נטען בהצלחה ל-Pinecone!")

print("✅ המידע עובד ונשמר בהצלחה בתיקייה המקומית!")