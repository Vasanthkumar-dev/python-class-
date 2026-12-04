# import numpy as np
# sonar=np.array([120,118,125,987,122,119,121])
# print(sonar[0],sonar[-1])
# print(sonar[2:5])
# print(sonar[::2])
# print(sonar[::-1])
# #------------------------------------------------------------------
# import numpy as np
# a=np.arange(12).reshape(3,4)
# print(a)
# print("a[1,2]  :",a[1,2])
# print("row 1  :",a[1])
# print(" coloumn 1 :",a[:,1])
# print("col 1 sum :",a[:,1].sum())
# print("block  :")
# print(a[0:2,1:3])
#--------------------------------------------------------------
# import numpy as np
# raw=np.array([10,20,30,40,50])
# first3=raw[:3]
# first3[0]=999
# print("first3 :",first3)
# print("raw :",raw)   # acting like aliasing 
#--------------------------------------------------------------
# import numpy as np
# raw=np.array([10,20,30,40,50])
# first3=raw[:3].copy() # an independent copy
# first3[0]=999
# print("first3 :",first3)
# print("raw :",raw)
#--------------------------------------------------------------
# import numpy as np
# sonar=np.array([120,118,125,987,122,119,1012,121])
# glitch=sonar>500
# print(glitch)
# print("glitches : ",sonar[glitch])
# print("clean :",sonar[~glitch])
# print("how many :",glitch.sum())
#--------------------------------------------------------------
# import numpy as np
# readings=np.array([3.2,-0.4,2.8,-1.1,4.0])
# readings[readings<0]=0
# print(readings)
#------------------------------------------------------------------
# import numpy as np
# battery=np.array([88,15,42,9,67])
# speed=np.array([0.6,0.8,0.0,0.7,0.5])
# risky=(battery<20) & (speed>0.5)
# idle=(speed==0)|(battery<10)
# print("risky :",risky,"--> robots",np.where(risky)[0])
# print("idle:",idle)
#--------------------------------------------------------------
import numpy as np
battery=np.array([88,15,42,9,67])
speed=np.array([0.6,0.8,0.0,0.7,0.5])
risky=(battery<20) and (speed>0.5)
idle=(speed==0) or (battery<10)
# and and or should be replaced with & and | for element-wise logical operations in numpy arrays.
#----------------------------------------------------------------------------------------------------
# import numpy as np
# names=np.array(["R1","R2","R3","D1","D2"])
# battery=np.array([88,15,42,9,67])
# print(names[[0,3]])
# print(names[battery<20])
#--------------------------------------------------------------

