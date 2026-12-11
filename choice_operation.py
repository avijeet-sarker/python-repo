num1=int(input("enter number_1:"))
num2=int(input("enter number_2:"))
op=input("enter operation:")

if op=="+":
 print("result:", num1+num2)
elif op=="-":
 print("result:", num1-num2)
elif op=="*":
 print("result:", num1*num2)
elif op=="/":
 if num2!=0:
  print("result:", num1/num2)
 else:
  print("ERROR")
else:
 print("Invalid operator")
