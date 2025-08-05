import sqlite3
conn =sqlite3.connect("lord_ko_file.db")
cursor =conn.cursor()
cursor.execute('''
CREATE TABLE IF NOT EXISTS data( 
               id INTEGER PRIMARY KEY,
                Academics  TEXT, 
                year INTEGER,
                GPA TEXT )
                ''')
cursor.execute("INSERT INTO data(Academics,year,GPA)VALUES('S.E.E',2020,'Pass')")
cursor.execute("SELECT * FROM data")
rows=cursor.fetchall()
for row in rows:
    print (row)