# import time
# import numpy as np
# n=1_000_000
# readings=list(range(n))
# arr=np.arange(n)
# start=time.perf_counter()
# total=0
# for r in readings:
#     total+=r
# loop_time=time.perf_counter()-start
# start=time.perf_counter()
# total_np=arr.sum()
# np_time=time.perf_counter()-start
# print("loop :",total,f"{loop_time*1000:.1f} ms")
# print("numpy:",total_np,f"{np_time*1000:.1f} ms")
# print (f"numpy is {loop_time/np_time:.1f} times faster than loop")
#------------------------------------------------------------------------------------------------------
# import numpy as np
# volts_list=[1.2,3.4,2.2]
# volts=np.array([1.2,3.4,2.2])
# print(volts_list*2) # list can be concatented in this way
# print(volts*2)   # numpy array can be added or multipied easily
# print(volts+1)
# print(type(volts))
#------------------------------------------------------------------------------------
import numpy as np
grid=np.array([[12,15,11],[14,90,13]])
print("shape:",grid.shape)
print("ndim:",grid.ndim)
print("size:",grid.size)
print("dtype:",grid.dtype)
#----------------------------------------------------------------------------------
# import numpy as np
# print(np.zeros((2, 3)))
# print(np.ones(4,dtype=int))
# print(np.full((2,2),7.5))
# print(np.arange(0,10,2))
# print(np.linspace(0,10,5))
# print(np.eye(3))
# print("zeros dtype:",np.zeros((2, 3),dtype=int))
#------------------------------------------------------------------------
# import numpy as np
# print(np.array([1,2,3]).dtype)
# print(np.array([1,2,3.5]).dtype)
# print(np.array([1,2,"3"]))
# print(np.array([1,2,"3"]).dtype)
#-----------------------------------------------------------
# import numpy as np
# battery=np.array([88,64,92])
# battery[1]=63.9
# print(battery)
# print((battery.dtype))
#-------------------------------------------------
# import numpy as np
# readings=np.array([12.1,12.4,12.2])
# readings=np.append(readings,12.6)
# print(readings)

# collected =[]
# for k in range(5):
#     collected.append(12.o+k*0.1)
# arr=np.array(collected)
# print()
#----------------------------------------------------------
""" create an array of the five ultrasonic readinds 120,118,125,130,119 centimeters. print its shape and dtype
its mean , and the whole array converted to meters -without a loop"""
import numpy as np
grid=np.array([120,118,125,130,111])
print("shape:",grid.shape)
print("mean:",grid.mean())
print("size:",grid.size)
print("dtype:",grid.dtype)
print("meters:",grid/100)
#---------------------------------------------------------------------------------------
