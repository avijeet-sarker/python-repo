light="green"

if(light=="red"):
    print("stop")
elif(light=="green"):
    print("go")
else:    
   print("end of code")   


marks= int(input("enter marks:"))   

if(marks>=90):
    grade="o"    
elif(marks<90 and marks>=80):
    grade="e"    
else:
    grade="a"  

print("grade of the student",grade)     