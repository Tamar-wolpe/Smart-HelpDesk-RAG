import gradio as gr
from dotenv import load_dotenv # הוספת ייבוא הספרייה
import os
import json
from llama_index.core import StorageContext, load_index_from_storage, Settings
from llama_index.core.llms import ChatMessage
from llama_index.llms.cohere import Cohere
from llama_index.embeddings.cohere import CohereEmbedding
from llama_index.core.workflow import StartEvent, StopEvent, Workflow, step, Event

# הגדרות נטפרי ו-SSL
os.environ['CURL_CA_BUNDLE'] = ''

# הגדרות מודלים
load_dotenv()  # טעינת משתני הסביבה מהקובץ .env
my_key = os.getenv("COHERE_API_KEY")
Settings.embed_model = CohereEmbedding(api_key=my_key, model_name="embed-multilingual-v3.0")
Settings.llm = Cohere(api_key=my_key, model="command-r-08-2024")

# טעינת אינדקס סמנטי
try:
    storage_context = StorageContext.from_defaults(persist_dir="./storage")
    index = load_index_from_storage(storage_context)
    print("✅ אינדקס סמנטי נטען")
except:
    print("⚠️ אזהרה: לא נמצא אינדקס ב-storage")

# אירועים ל-Workflow
class ExtractionEvent(Event):
    query: str

class RetrievalEvent(Event):
    query: str

class HelpDeskWorkflow(Workflow):
    
    @step
    async def router_step(self, ev: StartEvent) -> RetrievalEvent | ExtractionEvent:
        """חלק ב' של שלב ג': ניתוב חכם"""
        query = ev.query.lower()
        # מילות מפתח שמפעילות שליפה מובנית מה-JSON
        structured_keywords = ["רשימה", "כללים", "החלטות", "טבלה", "מהם ה", "אילו"]
        
        if any(word in query for word in structured_keywords):
            print("🔀 נותב למסלול נתונים מובנים (JSON)")
            return ExtractionEvent(query=ev.query)
        
        print("🔀 נותב למסלול חיפוש סמנטי (RAG)")
        return RetrievalEvent(query=ev.query)

    @step
    async def extraction_path(self, ev: ExtractionEvent) -> StopEvent:
        """שליפה מה-JSON שנוצר בשלב ג' חלק א'"""
        try:
            if not os.path.exists("extracted_data.json"):
                return StopEvent(result="שגיאה: קובץ הנתונים המובנים עדיין לא נוצר.")
            
            with open("extracted_data.json", "r", encoding="utf-8") as f:
                data = json.load(f)
            
            # סינון בסיסי לפי מילים בשאלה
            relevant = [item for item in data if any(word in item['title'].lower() or word in item['category'].lower() for word in ev.query.lower().split())]
            
            # אם לא נמצא סינון ספציפי, נציג את הפריטים העדכניים/ראשונים
            display_items = relevant if relevant else data[:15]
            
            res = "📊 **נתונים מובנים ממאגר המערכת:**\n\n"
            for i, item in enumerate(display_items, 1):
                res += f"{i}. **[{item['category']}]** {item['title']}: {item['content']}\n"
            
            return StopEvent(result=res)
        except Exception as e:
            return StopEvent(result=f"שגיאה בשליפת נתונים: {e}")

    @step
    async def retrieval_path(self, ev: RetrievalEvent) -> StopEvent:
        """חיפוש סמנטי רגיל (שלב ב')"""
        retriever = index.as_retriever(similarity_top_k=3)
        nodes = retriever.retrieve(ev.query)
        context = "\n".join([n.get_content() for n in nodes])
        sources = list(set([n.metadata.get('file_name', 'לא ידוע') for n in nodes]))
        
        msg = [
            ChatMessage(role="system", content="ענה בעברית מקצועית על סמך ההקשר המצורף."),
            ChatMessage(role="user", content=f"הקשר: {context}\n\nשאלה: {ev.query}")
        ]
        response = await Settings.llm.achat(msg)
        return StopEvent(result=f"{response.message.content}\n\n📍 **מקורות:** {', '.join(sources)}")

# הרצה
helpdesk_flow = HelpDeskWorkflow(timeout=120)

async def chat_interface(message, history):
    return await helpdesk_flow.run(query=message)

demo = gr.ChatInterface(fn=chat_interface, title="Smart HelpDesk - שלב ג' סופי")

if __name__ == "__main__":
    demo.launch()