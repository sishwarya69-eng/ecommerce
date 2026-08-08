sectionA = []

for i in range(4):
   name  = input("name :")
   mark = int(input("mark :"))

   if mark >= 90:
      grade="a"
   elif mark >=75:
      grade ="b"
   elif mark >= 50:
      grade ="c"
   elif mark >= 35:
      grade ="d"  
   else:
      grade = "f"

   sectionA.append ({
    "name" : name,
    "mark" : mark,
    "grade" :grade
   
})

print ("students details")

for student in sectionA:
    print("name :", student["name"])
    print("mark :", student["mark"])
    print("grade:", student["grade"])
    print()




       
   