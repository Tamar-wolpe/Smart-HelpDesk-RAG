import cohere
import os
from dotenv import load_dotenv 
load_dotenv()
co = cohere.Client(os.getenv("COHERE_API_KEY"))

models = co.models.list()

print("--- רשימת המודלים הזמינים עבורך ---")
for m in models.models:
    if "chat" in m.endpoints:
        print(f"Model Name: {m.name}")

# רציתי למצוא את כל המודלים הזמינים עם יכולת צאט,לכן הייתי צריכה להריץ את הסקריפט הזה כדי לראות את השמות המדויקים של המודלים. עכשיו אני יודעת שהמודל שאני רוצה להשתמש בו הוא "command-r-08-2024" כי הוא תומך בצאט ויכול לשמש ליצירת Embeddings.