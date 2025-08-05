import sqlite3
conn =sqlite3.connect("lord_databse.db")
cursor =conn.cursor()
cursor.execute('''
CREATE TABLE IF NOT EXISTS data( 
               id INTEGER PRIMARY KEY,
                Academics  TEXT, 
                year INTEGER,
                GPA TEXT )
                ''')
cursor.execute("INSERT INTO data(Academics,year,GPA)VALUES('S.E.E',2020,'Pass')")
data =[
    ('+2','2022','3.33')
]


cursor.execute("SELECT * FROM data")
rows=cursor.fetchall()
for row in rows:
    print (row)
