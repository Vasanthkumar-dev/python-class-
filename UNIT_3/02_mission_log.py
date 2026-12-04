#programs related to file
# f=open("mission.log","w")
# f.write("mission started\n")
# f.write("waypoint 1 reached\n")
# f.close()
#-------------------------------------------------------------------------------------------------------------------------
#the above method was used in previous versions of python ,in the latest version a key word callled "with" is used
# with open("mission.log","w") as f:
#     f.write("mission started\n")
#     f.write("waypoint 1 reached\n")

# with open("mission.log") as f:
#     content=f.read()
# print(content,end="")
# print("characters:",len(content))
# #-----------------------------------------------------------------------------------------------------------------------------
# with open("mission.log","w") as f:
#     f.write("mission started\n")
#     f.write("waypoint 1 reached\n")

# with open("mission.log") as f:
#     content=f.readline()
# print(content,end="")
# print("characters:",len(content))
# #---------------------------------------------------------------------
# with open("mission.log","w") as f:
#     f.write("mission started\n")
#     f.write("waypoint 1 reached\n")

# with open("mission.log") as f:
#     content=f.readlines()
# print(content,end="")
# print("characters:",len(content))
# #---------------------------------------------------------------------
# with open("mission.log","w") as f:
#     f.write("mission started\n")
#     f.write("waypoint 1 reached\n")

# with open("mission.log") as f:
#     content=f.read().splitlines()#splitline shld run on string not on object
# print(content,end="")
# print("characters:",len(content))
#-----------------------------------------------------------------------------------
# with open("mission.log","w") as f:
#     f.write("mission started\n")
#     f.write("waypoint 1 reached\n")
# with open("mission.log","a") as f:
#     f.write("waypoint 2 reached\n")

# with open("mission.log") as f:
#     content=f.read()
# print(content,end="")
# print("characters:",len(content))
#------------------------------------------------------
with open("mission.log","w") as f:
    f.write("09:00 start\n09:05 waypoint\n09:12" \
    "")
with open("events.txt","w") as f:
    for e in ["start","turn","stop"]:
        f.write(e)
print(open("events.txt").read())
with open("log.txt","w") as f:
    f.write("first line\n")
with open("mission.log") as f:
    print(f.read())