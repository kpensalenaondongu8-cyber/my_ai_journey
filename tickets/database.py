import sqlite3


conn = sqlite3.connect("ticket.db")
cursor = conn.cursor()

def init_db():
    cursor.execute(
        """CREATE TABLE IF NOT EXISTS tickets(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            original_message  TEXT NOT NULL,
            category TEXT NOT NULL,
            urgency TEXT NOT NULL,
            summary TEXT NOT NULL,
            status TEXT DEFAULT 'open'
        )"""
    )
def insert(tickets):
    for t in tickets:
        cursor.execute(
            """INSERT INTO tickets (original_message, category, urgency, summary) VALUES (?, ?, ?, ?)
                            (t["original_message"], t["category"], t["urgency"], t["summary"]),"""
        )

def get_ticket(category):
    cursor.execute("SELECT * FROM tickets WHERE category = ?", (category,),
    )
    return [dict(row) for row in cursor.fetchall()]

def update_ticket_status(ticket_id, new_status):
        cursor = conn.execute(
            "UPDATE tickets SET status = ? WHERE id = ?",
            (new_status, ticket_id),
        )
        return cursor.rowcount > 0 

if __name__ == "__main__":
    from classifiers import classify_tickets

    init_db()

    sample_messages = [
        "MY PACKAGE STILL ISNT HERE ITS BEEN 2 WEEKS!!",
        "Hey, I was charged twice for my subscription this month, please fix.",
        "The app crashes every time I click on my profile picture.",
    ]

    classified = classify_tickets(sample_messages)
    insert(classified)

    print("Billing tickets:", get_ticket("billing"))
    updated = update_ticket_status(1, "resolved")
    print("Ticket 1 updated:", updated)

