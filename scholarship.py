marks=[]
for i in range(5):
    marks.append(int(input("enter marks for subject (i+1):")))
percentage =sum(marks)/5
if percentage >= 90:
    print("Eligible for scholarship")
else:
    print("not eligible")