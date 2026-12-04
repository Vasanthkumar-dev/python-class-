# import numpy as np
# a = np.arange(6)
# print(a.reshape(2, 3))
# print(a.reshape(2, 3).shape)
# print(a.reshape(3, -1))
# print(a.reshape(2, 3).ravel())
#--------------------------------------------------------------
# import numpy as np
# stream=np.array([31.2,60,120,31.4,59,118,31.9,61,987,32.0,58,121,32.3,60,119])
# samples=stream.reshape(-1,3)
# print(samples.shape)
# print(samples)
# print("mean :",samples.mean(axis=0).round(1))
# print("max per sample :",samples.max(axis=1))
# --------------------------------------------------------------
# import numpy as np
# m=np.array([[1,2,3],[4,5,6]])
# print("sum all:",m.sum())
# print("axis=0 sum:",m.sum(axis=0))
# print("axis=1 sum:",m.sum(axis=1))
#--------------------------------------------------------------
# import numpy as np
# x=np.array([0.0,1.2,2.5])
# y=np.array([0.0,0.8,1.4])
# print(np.vstack([x,y]))
# print(np.column_stack([x,y]))
# print(np.concatenate([x,y]))
#-----------------------------------------------------------------
# import numpy as np
# battery=np.array([67,15,88,42,9])
# names=np.array(["R1,R2","R3","D1","D2"])

# print(np.sort(battery))
# order=np.argsort(battery)
# print(order)    
# print(names[order]) 
# print("lowest:",names[order[0]],"highest:",names[order[-1]])
#--------------------------------------------------------------
import numpy as np
sonar=np.array([120,118,125,987,122,119,1012,121])
spikes=np.where(sonar>500)[0]
print("spikes indices :",spikes)
print("max at value :",np.argmax(sonar))
cleaned=np.where(sonar>500,np.nan,sonar)
print(cleaned)
#--------------------------------------------------------------
""" reshape np.arange(1,13) into 4 samples by 3 sensors.print it, the mean of each sensor, and the index of the samples with the largest value of sensor 2 (the middle column)
. expected output in appendix D"""
import numpy as np
a = np.arange(1,13)
samples = a.reshape(4, 3)
print(samples)
print("mean of each sensor:", samples.mean(axis=0))
print("index of sample with largest value of sensor 2:", np.argmax(samples[:, 1]))
#---------------------------------------------------------------------------------------------------------------------------------------------------------------------------

