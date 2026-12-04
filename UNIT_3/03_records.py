# records=[("R25EV001","Ananya",86),("R25EV017","Bhuvan",90),("R25EV003","Chaitanya",78)]
# with open("students.csv","w") as f:
#     for srn,name,marks in records:
#         f.write(f"{srn},{name},{marks}\n")
# with open("students.csv") as f:
#     for line in f:
#         srn,name,marks=line.strip().split(",")
#         print(f"{name:<8} {srn} {int(marks):>3}")
#--------------------------------------------------------------------------
# with open("students.csv", "w") as f:
#     f.write("R25EV001,Ananya,86\nR25EV017,Bhuvan,90\nR25EV003,Chaitanya,78\n")
# with open("students.csv") as f:
#     lines=f.readlines()
# with open("students.csv", "w") as f:
#     for line in lines:
#         if line.startswith("R25EV017"):
#             line="R25EV017,Bhuvan,95\n"
#         f.write(line)
# print(open("students.csv").read(),end="")
#-----------------------------------------------------------------
with open("roster.txt", "w") as f:
    f.write("Aryan\nBhanu\nChandru\n")
with open("roster.txt") as f:
    names = [line.strip() for line in f]
print(names)
print("Bhanu present?", "Bhanu" in names)