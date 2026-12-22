import numpy as np
data=np.array([100,200,300,400,500])
shallow=data.view()
shallow[0]=10
print("original:",data)
print("copied:",shallow)