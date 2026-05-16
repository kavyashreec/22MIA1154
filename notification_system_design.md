# Notification System Design

## Stage 1 - API Design

### Fetch Notifications

GET /notifications/{student_id}

### Fetch Prioritized Notifications

GET /notifications/prioritized/{student_id}

### Mark Notification As Read

PATCH /notifications/{notification_id}/read

### Real-time Notifications

WebSockets can be used for real-time delivery to avoid constant polling.

---

## Stage 2 - Database Design

Recommended Database: PostgreSQL

### Notifications Table

| Column | Type |
|---|---|
| id | Integer |
| student_id | Integer |
| type | Varchar |
| message | Text |
| is_read | Boolean |
| created_at | Timestamp |

---

## Stage 3 - Query Optimization

### Slow Query

```sql
SELECT *
FROM notifications
WHERE student_id = 1042
AND is_read = false
ORDER BY created_at DESC;