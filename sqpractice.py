import sqlite3
conn =sqlite3.connect("mydatabase.db")
cursor =conn.cursor()
cursor. execute('''
CREATE TABLE IF NOT EXISTS users ( 
                id INTEGER PRIMARY KEY, 
                username TEXT NOT NULL,
                age INTEGER, 
                email TEXT UNIQUE)
                ''')
# cursor.execute("INSERT INTO users(username,age,email)VALUES('KRISH',20,'krish@gmail.com')")
users = [
    ('BOB',10,'BOB@GMAIL.COM'),
    ('GANG',10,'GANG@GMAIL.COM')
]
# cursor.executemany("INSERT INTO users(username,age,email)VALUES(?,?,?)",users)
# # Commit the transaction
# conn. commit()

cursor.execute("SELECT * FROM users")
rows=cursor.fetchall()
for row in rows:
    print (row)

# cursor.execute("SELECT * FROM users where id=2")
# filter_rows=cursor.fetchall()
# for row in filter_rows:
#     print (row)
    

# cursor.execute("UPDATE users SET age=50,  email='BOB530@GMAIL.COM' WHERE id=1")
# conn.commit()


cursor.execute("DELETE FROM users WHERE id=1")
conn.commit()
cursor.close()
conn.close()