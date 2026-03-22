# 📋 HelpDesk Database Specification

## מבנה בסיס הנתונים - Database Schema

### 🗂️ Tables

---

## 1. **Users** - טבלת משתמשים

| Field | Type | Constraints | Description |
|-------|------|-----------|-------------|
| `id` | INTEGER | PRIMARY KEY, AUTO INCREMENT | מזהה ייחודי למשתמש |
| `name` | VARCHAR(100) | NOT NULL | שם המשתמש |
| `email` | VARCHAR(100) | NOT NULL, UNIQUE | כתובת דוא"ל ייחודית |
| `password` | VARCHAR(255) | NOT NULL | סיסמה מוצפנת |
| `role` | VARCHAR(20) | NOT NULL | תפקיד: `customer`, `agent`, `admin` |
| `created_at` | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | תאריך יצירת החשבון |
| `updated_at` | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP ON UPDATE | תאריך עדכון אחרון |
| `is_active` | BOOLEAN | DEFAULT TRUE | האם המשתמש פעיל |

**Indexes:**
- `UNIQUE(email)` - למניעת כפילויות בדוא"ל
- `INDEX(role)` - לחיפוש משתמשים לפי תפקיד

---

## 2. **Priorities** - טבלת רמות דחיפות

| Field | Type | Constraints | Description |
|-------|------|-----------|-------------|
| `id` | INTEGER | PRIMARY KEY | מזהה רמת דחיפות |
| `name` | VARCHAR(50) | NOT NULL | שם הדחיפות: `Low`, `Medium`, `High` |
| `level` | INTEGER | NOT NULL | רמה מספרית (1, 2, 3) |
| `color` | VARCHAR(7) | | קוד צבע (HEX) للعرض |

**Sample Data:**
```
id=1, name='Low', level=1, color='#28a745'
id=2, name='Medium', level=2, color='#ffc107'
id=3, name='High', level=3, color='#dc3545'
```

---

## 3. **Statuses** - טבלת סטטוסים

| Field | Type | Constraints | Description |
|-------|------|-----------|-------------|
| `id` | INTEGER | PRIMARY KEY | מזהה סטטוס |
| `name` | VARCHAR(50) | NOT NULL | שם הסטטוס: `open`, `in_progress`, `closed`, `on_hold` |
| `description` | TEXT | | תיאור הסטטוס |

**Sample Data:**
```
id=1, name='open', description='פנייה חדשה שנפתחה'
id=2, name='in_progress', description='בטיפול על ידי סוכן'
id=3, name='closed', description='פנייה סגורה'
id=4, name='on_hold', description='פנייה מעוצרת בהמתנה'
```

---

## 4. **Tickets** - טבלת פניות

| Field | Type | Constraints | Description |
|-------|------|-----------|-------------|
| `id` | INTEGER | PRIMARY KEY, AUTO INCREMENT | מזהה ייחודי לפנייה |
| `subject` | VARCHAR(200) | NOT NULL | נושא הפנייה |
| `description` | TEXT | NOT NULL | תיאור מפורט של הבעיה |
| `created_by` | INTEGER | NOT NULL, FOREIGN KEY | מזהה המשתמש שפתח את הפנייה |
| `assigned_to` | INTEGER | NULLABLE, FOREIGN KEY | מזהה הסוכן המטפל (אם הוקצה) |
| `priority_id` | INTEGER | NOT NULL, FOREIGN KEY (DEFAULT=2) | רמת דחיפות |
| `status_id` | INTEGER | NOT NULL, FOREIGN KEY (DEFAULT=1) | סטטוס הפנייה |
| `status_name` | VARCHAR(50) | | שם הסטטוס (עבור קריאה מהירה) |
| `created_at` | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | תאריך פתיחת הפנייה |
| `updated_at` | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP ON UPDATE | תאריך עדכון אחרון |
| `closed_at` | TIMESTAMP | NULLABLE | תאריך סגירת הפנייה |
| `resolution` | TEXT | NULLABLE | תיאור הפתרון |

**Foreign Keys:**
- `created_by` → `users.id`
- `assigned_to` → `users.id`
- `priority_id` → `priorities.id`
- `status_id` → `statuses.id`

**Indexes:**
- `INDEX(created_by)` - לחיפוש פניות לפי לקוח
- `INDEX(assigned_to)` - לחיפוש פניות לפי סוכן מטפל
- `INDEX(status_id)` - לחיפוש לפי סטטוס
- `INDEX(created_at)` - למיון לפי תאריך
- `UNIQUE INDEX(id, created_by)` - לחיפוש מהיר

---

## 5. **Comments** - טבלת תגובות והודעות

| Field | Type | Constraints | Description |
|-------|------|-----------|-------------|
| `id` | INTEGER | PRIMARY KEY, AUTO INCREMENT | מזהה ייחודי לתגובה |
| `ticket_id` | INTEGER | NOT NULL, FOREIGN KEY | מזהה הפנייה |
| `user_id` | INTEGER | NOT NULL, FOREIGN KEY | מזהה המשתמש שכתב את התגובה |
| `message` | TEXT | NOT NULL | תוכן ההודעה |
| `is_internal` | BOOLEAN | DEFAULT FALSE | האם זוהי הערה פנימית (אינה גלויה ללקוח) |
| `created_at` | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | תאריך כתיבת התגובה |
| `updated_at` | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP ON UPDATE | תאריך עדכון ההודעה |

**Foreign Keys:**
- `ticket_id` → `tickets.id` (ON DELETE CASCADE)
- `user_id` → `users.id`

**Indexes:**
- `INDEX(ticket_id)` - לחיפוש תגובות לפי פנייה
- `INDEX(user_id)` - לחיפוש תגובות לפי משתמש
- `INDEX(created_at)` - למיון לפי תאריך

---

## 6. **Attachments** (אופציונלי) - טבלת קבצים מצורפים

| Field | Type | Constraints | Description |
|-------|------|-----------|-------------|
| `id` | INTEGER | PRIMARY KEY, AUTO INCREMENT | מזהה ייחודי לקובץ |
| `ticket_id` | INTEGER | NULLABLE, FOREIGN KEY | מזהה הפנייה (אם קשור) |
| `comment_id` | INTEGER | NULLABLE, FOREIGN KEY | מזהה התגובה (אם קשור) |
| `user_id` | INTEGER | NOT NULL, FOREIGN KEY | מזהה המשתמש שהעלה את הקובץ |
| `file_name` | VARCHAR(255) | NOT NULL | שם הקובץ |
| `file_path` | VARCHAR(255) | NOT NULL | נתיב הקובץ בשרת |
| `file_size` | INTEGER | | גודל הקובץ בבייטים |
| `mime_type` | VARCHAR(100) | | סוג MIME של הקובץ |
| `created_at` | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | תאריך העלאת הקובץ |

---

## 📊 Relationships Diagram

```
Users
├── created_by ──→ Tickets
├── assigned_to ──→ Tickets
└── user_id ──→ Comments
         ├── Comments ──→ Tickets
         └── Comments ──→ Attachments

Tickets
├── priority_id ──→ Priorities
└── status_id ──→ Statuses
```

---

## 🔐 Role-Based Access Control (RBAC)

### Permissions by Role:

| Action | Customer | Agent | Admin |
|--------|----------|-------|-------|
| Create Ticket | ✅ | ✅ | ✅ |
| View Own Tickets | ✅ | ❌ | ✅ |
| View Assigned Tickets | ❌ | ✅ | ✅ |
| View All Tickets | ❌ | ❌ | ✅ |
| Add Comments | ✅ | ✅ | ✅ |
| Assign Ticket | ❌ | ❌ | ✅ |
| Change Ticket Status | ❌ | ✅ | ✅ |
| Close Ticket | ✅ | ✅ | ✅ |
| Manage Users | ❌ | ❌ | ✅ |
| View Reports | ❌ | ❌ | ✅ |

---

## 📝 Notes

- **Soft Deletes:** יש להשקול הוספת `deleted_at` לטבלות `users` ו`tickets` לצורך שמירת נתונים היסטוריים
- **Auditing:** רצוי הוספת טבלת `audit_log` לשמירת כל השינויים المهمة
- **Performance:** יש להוסיף indexes על fields שנחוצים לחיפוש וסינון תדיר
- **Caching:** ניתן להשתמש ב-Redis לקצ"ה של תוצאות תכופות
