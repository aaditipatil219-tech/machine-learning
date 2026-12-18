# import numpy as np
# arr=np.array([10,20,30,40,50])
# result=arr*2
# print(result)


import numpy as np
items=np.array(['shoes','shirts','pants','chasma'])
products=np.array([1000,500,700,200])
result=products+products*0.10
print(result)
for name,price in zip(items,result):
    print(f"{name} : {price}")