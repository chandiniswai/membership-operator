# write a program to show students grades by entering 5 subjects marks and then calcutating average marks and grade.
math=int(input("enter your math grade:"))
english=int(input("enter your english grade:"))
chemistry=int(input("enter your chemistry grade:"))
biology=int(input("enter your biology grade:"))
history=int(input("enter your history grade:"))
sum=math+english+chemistry+biology+history
prc=sum//5
validrange=range(0,101)
if prc not in validrange:
    print("invalid input")
elif prc in range(91,101):
    print("grade is A")
elif prc in range(81,91):
    print("grade is B")
elif prc in range(71,81):
    print("grade is C")
elif prc in range(61,71):
    print("grade is D")
else:
    print("grade is F")