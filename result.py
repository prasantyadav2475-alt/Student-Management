import mysql.connector
conn=mysql.connector.connect(
    host="localhost",
    user="root",
    password="140416",
    database="university"
)
cursor=conn.cursor()
#  save data my sql
def sava_data(roll_no,name,Branch,c_marks,cpp_marks,python,total,percentage):
    query="""INSERT INTO records
    (roll_no,name,Branch,c_marks,cpp_marks,python,total,percentage)
    values(%s,%s,%s,%s,%s,%s,%s,%s)"""
    values=(roll_no,name,Branch,c_marks,cpp_marks,python,total,percentage)
    cursor.execute(query,values)  
    conn.commit()
   # notepad data insert
    with open("info.txt","a") as file:
      file.write("-" * 60+"\n")
      file.write(f"roll_no     :{roll_no}\n")
      file.write(f"name        :{name}\n")
      file.write(f"Branch      :{Branch}\n")
      file.write(f"c_marks     :{c_marks}\n")
      file.write(f"cpp_marks   :{cpp_marks}\n")
      file.write(f"python      :{python}\n")
      file.write(f"total       :{total}\n")
      file.write(f"percentage  :{percentage}\n")
      file.write("-" * 60+"\n")
def all_record():
   print("Details⬇️")
   roll_no=int(input("Enter the roll no: "))
   name=input("Enter the name: ")
   Branch=input("Enter your branch: ")
   c_marks=float(input("Enter marks you got in C : "))
   cpp_marks=float(input("Enter marks you got in C++ : "))
   python=float(input("Enter marks you got in python: "))
   total=c_marks+cpp_marks+python
   percentage=total*(100/300) 
   sava_data(roll_no,name,Branch,c_marks,cpp_marks,python,total,percentage)   
   print("Data Insertertion Completed✅")
def down_result():
   roll_no=int(input("Enter roll no: "))
   query="select * from records where roll_no=%s"
   cursor.execute(query,(roll_no,))
   result=cursor.fetchone()
   if result:
      print(f"roll_no    :{result[0]}")
      print(f"name       :{result[1]}")
      print(f"Branch     :{result[2]}")
      print(f"c_marks    :{result[3]}")
      print(f"cpp_marks  :{result[4]}")
      print(f"pyhton     :{result[5]}")
      print(f"total      :{result[6]}")
      print(f"percentage :{result[7]:.2f}%")
      sava_data(result[0],result[1],result[2],result[3],result[4],result[5],result[6],result[7])
      print("Data Downloaded Successfully✅")
   else:
      print("invalid result❌")
while True:
   print("----------Student Management System-----------") 
   print("1. Add Student record:")
   print("2. Download Student result") 
   choice=int(input("Enter your choice (1 or 2): "))
   if choice==1:
      all_record()
   elif choice==2:
      down_result()  
   else:
      print("Invalid choice❌")  
   break   
   
        
