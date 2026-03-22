import os
import json
import re
from dotenv import load_dotenv 
import time
from llama_index.core import SimpleDirectoryReader, Settings
from llama_index.llms.cohere import Cohere
from llama_index.core.llms import ChatMessage

# הגדרות נטפרי
os.environ['CURL_CA_BUNDLE'] = ''

# הגדרות מודל - הוספנו timeout של 300 שניות (5 דקות)
load_dotenv()  # טעינת משתני הסביבה מהקובץ .env
my_key = os.getenv("COHERE_API_KEY")
llm = Cohere(api_key=my_key, model="command-r-08-2024", timeout=300)

def run_extraction():
    if not os.path.exists("./data"):
        print("❌ תיקיית ./data לא נמצאה!")
        return

    reader = SimpleDirectoryReader("./data") 
    documents = reader.load_data()
    all_extracted_items = []
    
    print(f"⏳ מתחיל חילוץ מ-{len(documents)} מסמכים... (זה עשוי לקחת זמן, נא להמתין)")
    
    for doc in documents:
        # דילוג על קבצים ריקים מדי
        if len(doc.text.strip()) < 10:
            continue
            
        filename = doc.metadata.get('file_name', 'unknown')
        success = False
        attempts = 0
        
        while not success and attempts < 2: # ניסיון חוזר אחד אם נכשל
            try:
                print(f"🔄 מעבד את: {filename} (ניסיון {attempts + 1})...")
                
                prompt = (
                    "חלץ את כל הכללים, ההנחיות וההחלטות מהטקסט הבא בפורמט JSON בלבד.\n"
                    "הפורמט: רשימה של אובייקטים עם השדות: category, title, content.\n"
                    f"טקסט:\n{doc.text[:10000]}" # הגבלת טקסט למניעת עומס יתר
                )
                
                response = llm.chat([ChatMessage(role="user", content=prompt)])
                content = str(response.message.content)

                json_match = re.search(r'\[\s*{.*}\s*\]', content, re.DOTALL)
                if json_match:
                    items = json.loads(json_match.group())
                    all_extracted_items.extend(items)
                    print(f"✅ הצלחתי! חולצו {len(items)} פריטים מ-{filename}")
                    success = True
                else:
                    print(f"⚠️ לא נמצא JSON ב-{filename}, מנסה שוב...")
                    attempts += 1
                    
            except Exception as e:
                print(f"❌ שגיאה ב-{filename}: {e}")
                attempts += 1
                time.sleep(5) # המתנה קלה לפני ניסיון חוזר
    
    with open("extracted_data.json", "w", encoding="utf-8") as f:
        json.dump(all_extracted_items, f, ensure_ascii=False, indent=4)
    
    print(f"\n✨ סיום! {len(all_extracted_items)} פריטים נשמרו ב-extracted_data.json")

if __name__ == "__main__":
    run_extraction()