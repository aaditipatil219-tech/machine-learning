# import numpy as np
# arr=np.array([10,20,30,40,50])
# result=arr*2
# print(result)


# import numpy as np
# items=np.array(['shoes','shirts','pants','chasma'])
# products=np.array([1000,500,700,200])
# result=products+products*0.10
# print(result)
# for name,price in zip(items,result):
#     print(f"{name} : {price}")
    
    
import numpy as np
a=np.array([[1,2,3],[4,5,6]])
b=np.array([1,2,3])
print(a+b)

import numpy as np
names=np.array(['aditi','swati','priya','neha'])
marks=np.array([90,80,70,60])
result=marks+5
print(result)
for name,mark in zip(names,result):
    print(f"{name} : {mark}")