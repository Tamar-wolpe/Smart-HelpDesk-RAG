import os
import ssl
from dotenv import load_dotenv 
from llama_index.core import StorageContext, load_index_from_storage, Settings
from llama_index.embeddings.cohere import CohereEmbedding
from llama_index.llms.cohere import Cohere

# 1. תיקוני נטפרי
ssl._create_default_https_context = ssl._create_unverified_context
os.environ['CURL_CA_BUNDLE'] = ""
os.environ['PYTHONHTTPSVERIFY'] = '0'

# 2. מפתח Cohere
load_dotenv()
my_cohere_key = os.getenv("COHERE_API_KEY")

# 3. הגדרת המודלים ב-Settings (זה ימנע ממנו לחפש את OpenAI)
Settings.embed_model = CohereEmbedding(
    api_key=my_cohere_key, 
    model_name="embed-english-v3.0"
)
Settings.llm = Cohere(api_key=my_cohere_key, model="command-r-08-2024")

# 4. טעינת האינדקס מהתיקייה המקומית
print("🔄 טוען את בסיס הנתונים ומחבר למודל השפתי...")
storage_context = StorageContext.from_defaults(persist_dir="./storage")
index = load_index_from_storage(storage_context)

# 5. יצירת מנוע שאילתות
query_engine = index.as_query_engine()

# 6. שאלה לדוגמה
question = "מהן שלוש רמות ההרשאה במערכת ומה כל אחת יכולה לעשות?"
print(f"\n🤔 שואל את המערכת: {question}")

response = query_engine.query(question)

print(f"\n--- תשובת המערכת ---")
print(response)