import sqlite3
conn =sqlite3.connect("kriss_database.db")
cursor =conn.cursor()
cursor.execute('''
CREATE TABLE IF NOT EXISTS data( 
               id INTEGER PRIMARY KEY,
                Academics  TEXT, 
                year INTEGER,
                GPA TEXT )
                ''')
cursor.execute("INSERT INTO data(Academics,year,GPA)VALUES('S.E.E',2020,'Pass')")
conn.commit()
conn.close()