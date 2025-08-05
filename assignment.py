# # #question 1:
# # '''Get the sum of diagonal value of matrix matri=[

# #         [1,2,3]
# #         [4,5,6]
# #         [6,7,8]
# #     ]
# # '''
# # matrix = [[1, 2, 3],
# #           [4, 5, 6],
# #           [7, 8, 9]]


# # diagonal_sum = matrix[0][0] + matrix[1][1] + matrix[2][2]

# # print("Sum of primary diagonal:", diagonal_sum)
 




# #  #question 2:
# # '''''''''
 
# #  value=[1,2,3,4,5,6,7]
# # output=[1,4,9,16,25,36,49]
# # use the list comprehesion in variable and get the square of each value and save to output

# # '''''''''

# # value = [1, 2, 3, 4, 5, 6, 7]
# # output = [x**2 for x in value]
# # print("Output:", output)





# # #question 3:
# # '''''
# # lst=[]
# # "add the elements on tis list getting from the user"
# # lst=[1,2,3,4,5]\

# # "update the value 2 in list with thwe value form user"
# # lst=[1,1,1,1,2,3,4,5,6]

# # "remove all 1 form the list"
# # "output=[2,3,4,5,6]"
# # '''






# # lst = []
# # n = int(input("How many elements do you want to add to the list? "))
# # for i in range(n):
# #     element = int(input(f"Enter element {i + 1}: ")) 
# #     lst.append(element)  
# # print("The list is:", lst)




# # lst = [1, 1, 1, 1, 2, 3, 4, 5, 6]
# # new_value = int(input("Enter a new value to replace 2: "))
# # lst = [new_value if x == 2 else x for x in lst]
# # print("Updated list:", lst)





# # lst = [1, 1, 1, 1, 2, 3, 4, 5, 6]
# # lst = [x for x in lst if x != 1]
# # print("Updated list:", lst)



# # set1={1,0}
# # print(set1)


# # set1={1,2,3,4}
# # set2={3,4,5,6}
# # print(set1|set2)
# # print(set1 & set2)
# # print(set1-set2)
# # print(set1^set2)

# dict["Name"]=input("Enter your name: "),
# dict["Age"]=input("Enter your Age: "),
# dict["Contact"]=input("Enter your Contact: ")
# print("Updated dictionary ", dict)

# dict={

#     "Name":"Lord",
#     "Age":"100",
#     "Contact":"9869696969"
# }

# for k,v in dict.items():
#     print(k)





# student = {
#     'name': 'Krish',
#     'age': 20,
#     'grades': {
#         'math': 90,
#         'history': 85,
#         'science': 95
#     },MZZ
#     'contact': {
#         'email': 'krish@lord.com',
#         'phone': '123-456-7890'
#     }
# }


# print("Name:", student['name'])
# print("Age:", student['age'])
# print("Email:", student['contact']['email'])
# print("Phone:", student['contact']['phone'])
# print("Grades:", student['grades'])

    

# total_grades = sum(student['grades'].values())

# print("Total Grades:", total_grades)








def add():
    a=10
    b-20
    result=a+b
    print(result)
    add()



# def add(a,b):
#     result=a+b
#     print(result)
#     x=5
#     y=10
#     add(x,y)



# def add(a,b):
#         result=a+b
#         print(result)
#         return result
# final_result=add(5,6)
# print(final_result)



# import matplotlib.pyplot as plt
# x = [1, 2,3,4,5]
# y = [2,3,5,7,11]
# x1 = [16,7, 8,9,10]
# y1 = [2,3,5,7,11]
# pIt-plot(x,y, marker='o',linestyle='-',color='b',label='Prime Numbers')
# plt. plot (x1,y1, marker='o' ,linestyle='-' ,color='r' ,label='Numbers')
# plt-xlabel ('X Axís')
# plt.ylabel('Y Axis')
# plt. title( 'Prima numbers Plot')
# plt. legend ()
# plt. show()


# import matplotlib.pyplot as plt
# x = [1,2,3,4,5]
# y = [2,3,5,7,11]
# x1 = [6,7,8,9,10]
# y1 = [2,3,5,7,11]
# plt.plot(x,y, marker='o',linestyle='-',color='b',label='Prime Numbers')
# plt.plot(x1,y1, marker='o',linestyle='-',color='r',label='Numbers')
# plt.xlabel ('X Axís')
# plt.ylabel('Y Axis')
# plt.title('Prime numbers Plot')
# plt.legend()
# plt.show()




# import csv
# with open('hello.csv', 'r') as file:
#     reader = csv.DictReader(file)
#     data = list(reader)

# for row in data:
#     row['sum'] = int(row['science']) + int(row['maths']) + int(row['english'])


# with open('hello1.csv', 'w', newline='') as file:
#     fieldnames = list(data[0].keys())
#     writer = csv.DictWriter(file, fieldnames=fieldnames)
#     writer.writeheader()
#     writer.writerows(data)

# import sqlite3

# # Constants
# FULL_MARKS = 500
# PASS_MARK = 100

# # DB setup
# def init_db():
#     conn = sqlite3.connect("marksheet.db")
#     cur = conn.cursor()
#     cur.execute("""
#         CREATE TABLE IF NOT EXISTS students (
#             roll INTEGER PRIMARY KEY,
#             name TEXT,
#             subject1 INTEGER,
#             subject2 INTEGER,
#             subject3 INTEGER,
#             percentage REAL
#         )
#     """)
#     conn.commit()
#     conn.close()

# # Add student record
# def add_student():
#     try:
#         roll = int(input("Enter Roll No: "))
#         name = input("Enter Name: ")
#         s1 = int(input("Enter marks in Subject 1: "))
#         s2 = int(input("Enter marks in Subject 2: "))
#         s3 = int(input("Enter marks in Subject 3: "))
#         s4 = int(input("Enter marks in Subject 4: "))
#         s5 = int(input("Enter marks in Subject 5: "))
#         total = s1 + s2 + s3 + s5 + s5
#         percentage = (total / FULL_MARKS) * 100

#         conn = sqlite3.connect("marksheet.db")
#         cur = conn.cursor()
#         cur.execute("INSERT INTO students VALUES (?, ?, ?, ?, ?, ?)", (roll, name, s1, s2, s3, s4, s5, percentage))
#         conn.commit()
#         conn.close()
#         print("✅ Record added successfully.")
#     except Exception as e:
#         print("❌ Error:", e)

# # View student record
# def view_student():
#     try:
#         roll = int(input("Enter Roll No to view: "))
#         conn = sqlite3.connect("marksheet.db")
#         cur = conn.cursor()
#         cur.execute("SELECT * FROM students WHERE roll=?", (roll,))
#         data = cur.fetchone()
#         conn.close()

#         if data:
#             print(f"Roll: {data[0]}, Name: {data[1]}")
#             print(f"Marks: {data[2]}, {data[3]}, {data[4]}")
#             print(f"Percentage: {data[5]:.2f}%")
#         else:
#             print("⚠️ No record found.")
#     except Exception as e:
#         print("❌ Error:", e)

# # Update student record
# def update_student():
#     try:
#         roll = int(input("Enter Roll No to update: "))
#         s1 = int(input("New marks in Subject 1: "))
#         s2 = int(input("New marks in Subject 2: "))
#         s3 = int(input("New marks in Subject 3: "))
#         s4 = int(input("New marks in Subject 4: "))
#         s5 = int(input("New marks in Subject 5: "))
#         percentage = ((s1 + s2 + s3 +s4 +s5) / FULL_MARKS) * 100

#         conn = sqlite3.connect("marksheet.db")
#         cur = conn.cursor()
#         cur.execute("UPDATE students SET subject1=?, subject2=?, subject3=?, percentage=? WHERE roll=?",
#                     (s1, s2, s3, s4, s5, percentage, roll))
#         conn.commit()
#         conn.close()
#         print("✅ Record updated.")
#     except Exception as e:
#         print("❌ Error:", e)

# # Delete student record
# def delete_student():
#     try:
#         roll = int(input("Enter Roll No to delete: "))
#         conn = sqlite3.connect("marksheet.db")
#         cur = conn.cursor()
#         cur.execute("DELETE FROM students WHERE roll=?", (roll,))
#         conn.commit()
#         conn.close()
#         print("✅ Record deleted.")
#     except Exception as e:
#         print("❌ Error:", e)

# # Generate marksheet file
# def generate_marksheet():
#     try:
#         roll = int(input("Enter Roll No to generate marksheet: "))
#         conn = sqlite3.connect("marksheet.db")
#         cur = conn.cursor()
#         cur.execute("SELECT * FROM students WHERE roll=?", (roll,))
#         data = cur.fetchone()
#         conn.close()

#         if data:
#             filename = f"marksheet_{roll}.txt"
#             with open(filename, "w") as f:
#                 f.write(f"Marksheet for Roll No: {data[0]}\n")
#                 f.write(f"Name: {data[1]}\n")
#                 f.write(f"Subject 1: {data[2]}\nSubject 2: {data[3]}\nSubject 3: {data[4]}\n")
#                 f.write(f"Percentage: {data[5]:.2f}%\n")
#                 f.write("Status: " + ("Pass" if (data[2]+data[3]+data[4]) >= PASS_MARK else "Fail"))
#             print(f"✅ Marksheet generated: {filename}")
#         else:
#             print("⚠️ No data found.")
#     except Exception as e:
#         print("❌ Error:", e)

# # Main menu
# def menu():
#     while True:
#         print("\n--- Mark Sheet Record System ---")
#         print("1. Add Student")
#         print("2. View Student")
#         print("3. Update Student")
#         print("4. Delete Student")
#         print("5. Generate Marksheet")
#         print("6. Exit")

#         choice = input("Enter your choice (1-6): ")

#         if choice == '1':
#             add_student()
#         elif choice == '2':
#             view_student()
#         elif choice == '3':
#             update_student()
#         elif choice == '4':
#             delete_student()
#         elif choice == '5':
#             generate_marksheet()
#         elif choice == '6':
#             print("Exiting...")
#             break
#         else:
#             print("❗ Invalid choice. Try again.")

# # Run the program
# if __name__ == "__main__":
#     init_db()
#     menu()




# import sqlite3

# # Constants
# FULL_MARKS = 500
# PASS_MARK = 100  # You can update this to per-subject logic if needed

# # DB setup
# def init_db():
#     conn = sqlite3.connect("marksheet.db")
#     cur = conn.cursor()
#     cur.execute("""
#         CREATE TABLE IF NOT EXISTS students (
#             roll INTEGER PRIMARY KEY,
#             name TEXT,
#             ifa INTEGER,
#             java INTEGER,
#             os INTEGER,
#             math INTEGER,
#             networking INTEGER,
#             percentage REAL
#         )
#     """)
#     conn.commit()
#     conn.close()

# # Add student record
# def add_student():
#     try:
#         roll = int(input("Enter Roll No: "))
#         name = input("Enter Name: ")
#         ifa = int(input("Enter marks in IFA: "))
#         java = int(input("Enter marks in JAVA: "))
#         os = int(input("Enter marks in OS: "))
#         math = int(input("Enter marks in MATH: "))
#         networking = int(input("Enter marks in Advance Networking: "))
#         total = ifa + java + os + math + networking
#         percentage = (total / FULL_MARKS) * 100

#         conn = sqlite3.connect("marksheet.db")
#         cur = conn.cursor()
#         cur.execute("INSERT INTO students VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
#                     (roll, name, ifa, java, os, math, networking, percentage))
#         conn.commit()
#         conn.close()
#         print("✅ Record added successfully.")
#     except Exception as e:
#         print("❌ Error:", e)

# # View student record
# def view_student():
#     try:
#         roll = int(input("Enter Roll No to view: "))
#         conn = sqlite3.connect("marksheet.db")
#         cur = conn.cursor()
#         cur.execute("SELECT * FROM students WHERE roll=?", (roll,))
#         data = cur.fetchone()
#         conn.close()

#         if data:
#             print(f"Roll: {data[0]}, Name: {data[1]}")
#             print(f"IFA: {data[2]}, JAVA: {data[3]}, OS: {data[4]}, MATH: {data[5]}, NETWORKING: {data[6]}")
#             print(f"Percentage: {data[7]:.2f}%")
#         else:
#             print("⚠️ No record found.")
#     except Exception as e:
#         print("❌ Error:", e)

# # Update student record
# def update_student():
#     try:
#         roll = int(input("Enter Roll No to update: "))
#         ifa = int(input("New marks in IFA: "))
#         java = int(input("New marks in JAVA: "))
#         os = int(input("New marks in OS: "))
#         math = int(input("New marks in MATH: "))
#         networking = int(input("New marks in Advance Networking: "))
#         total = ifa + java + os + math + networking
#         percentage = (total / FULL_MARKS) * 100

#         conn = sqlite3.connect("marksheet.db")
#         cur = conn.cursor()
#         cur.execute("""
#             UPDATE students
#             SET ifa=?, java=?, os=?, math=?, networking=?, percentage=?
#             WHERE roll=?
#         """, (ifa, java, os, math, networking, percentage, roll))
#         conn.commit()
#         conn.close()
#         print("✅ Record updated.")
#     except Exception as e:
#         print("❌ Error:", e)

# # Delete student record
# def delete_student():
#     try:
#         roll = int(input("Enter Roll No to delete: "))
#         conn = sqlite3.connect("marksheet.db")
#         cur = conn.cursor()
#         cur.execute("DELETE FROM students WHERE roll=?", (roll,))
#         conn.commit()
#         conn.close()
#         print("✅ Record deleted.")
#     except Exception as e:
#         print("❌ Error:", e)

# # Generate marksheet file
# def generate_marksheet():
#     try:
#         roll = int(input("Enter Roll No to generate marksheet: "))
#         conn = sqlite3.connect("marksheet.db")
#         cur = conn.cursor()
#         cur.execute("SELECT * FROM students WHERE roll=?", (roll,))
#         data = cur.fetchone()
#         conn.close()

#         if data:
#             filename = f"marksheet_{roll}.txt"
#             with open(filename, "w") as f:
#                 f.write(f"Marksheet for Roll No: {data[0]}\n")
#                 f.write(f"Name: {data[1]}\n")
#                 f.write(f"IFA: {data[2]}\nJAVA: {data[3]}\nOS: {data[4]}\nMATH: {data[5]}\nNETWORKING: {data[6]}\n")
#                 f.write(f"Percentage: {data[7]:.2f}%\n")
#                 f.write("Status: " + ("Pass" if (data[2] + data[3] + data[4] + data[5] + data[6]) >= PASS_MARK else "Fail"))
#             print(f"✅ Marksheet generated: {filename}")
#         else:
#             print("⚠️ No data found.")
#     except Exception as e:
#         print("❌ Error:", e)

# # Main menu
# def menu():
#     while True:
#         print("\n--- Mark Sheet Record System ---")
#         print("1. Add Student")
#         print("2. View Student")
#         print("3. Update Student")
#         print("4. Delete Student")
#         print("5. Generate Marksheet")
#         print("6. Exit")

#         choice = input("Enter your choice (1-6): ")

#         if choice == '1':
#             add_student()
#         elif choice == '2':
#             view_student()
#         elif choice == '3':
#             update_student()
#         elif choice == '4':
#             delete_student()
#         elif choice == '5':
#             generate_marksheet()
#         elif choice == '6':
#             print("Exiting...")
#             break
#         else:
#             print("❗ Invalid choice. Try again.")

# # Run
# if __name__ == "__main__":
#     init_db()
#     menu()






