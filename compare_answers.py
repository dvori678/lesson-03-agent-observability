import sqlite3

def load(path):
    con = sqlite3.connect(path)
    rows = con.execute("""
        select c.user_id, m.turn, u.content, m.content
        from messages m
        join messages u on u.conversation_id = m.conversation_id and u.turn = m.turn and u.role = 'user'
        join conversations c on c.id = m.conversation_id
        where m.role = 'assistant'""").fetchall()
    return {(r[0], r[1], r[2]): r[3] for r in rows}

before, after = load("runs/before.db"), load("runs/after.db")
diff = [(k, before[k], after[k]) for k in before if k in after and before[k] != after[k]]
print(f"{len(before)} answers, {len(diff)} changed\n")
for k, b, a in diff:
    print("Q:", k[2])
    print("  before:", b[:90])
    print("  after: ", a[:90], "\n")