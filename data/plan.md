📅 HelpDesk Development Plan - Q1 2026
🎯 Project Overview
הקמת מערכת HelpDesk מלאה לניהול קריאות שירות, הכוללת ממשק לקוח, ממשק סוכן ופאנל ניהול.

🛠️ Phase 1: Infrastructure & DB Setup (Weeks 1-2)
[ ] DB Implementation: הקמת הטבלאות לפי ה-Spec (Users, Tickets, Statuses, Priorities).

[ ] Authentication System: מימוש רישום והתחברות עם JWT ו-bcrypt להצפנת סיסמאות.

[ ] Seed Data: הכנסת נתונים ראשוניים לטבלאות הסטטוסים והדחיפות.

🚀 Phase 2: Core Features - Backend (Weeks 3-5)
[ ] Ticket CRUD: יצירה, קריאה, עדכון ומחיקה (רכה) של פניות.

[ ] Assignment Logic: מנגנון שיוך פניות לסוכנים (ידני על ידי אדמין).

[ ] Comments Engine: מערכת תגובות הכוללת תמיכה בהערות פנימיות (Internal Notes) לסוכנים בלבד.

[ ] File Uploads: אינטגרציה עם AWS S3 לשמירת קבצים מצורפים.

🎨 Phase 3: Frontend Development (Weeks 6-8)
[ ] Customer Dashboard: תצוגת פניות פתוחות/סגורות עבור הלקוח.

[ ] Agent Workspace: תצוגת "תור עבודה" לסוכנים עם מיון לפי דחיפות.

[ ] Admin Panel: ניהול משתמשים וצפייה בדוחות סטטיסטיים.

🔍 Phase 4: Optimization & Security (Weeks 9-10)
[ ] Caching: הטמעת Redis לשיפור ביצועים בשאילתות כבדות של דוחות.

[ ] Audit Log: רישום היסטוריית שינויים (מי שינה סטטוס ומתי).

[ ] Testing: כתיבת בדיקות יחידה (Unit Tests) למנגנון ה-RBAC.

⚠️ Known Risks & Constraints
Performance: עומס על טבלת ה-Comments במידה ויהיו מאות תגובות לפנייה אחת.

Security: לוודא שלקוח לא יכול לצפות ב-Internal Notes של סוכנים דרך ה-API.