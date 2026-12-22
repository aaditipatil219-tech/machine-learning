# import numpy as np
# data=np.array([100,200,300,400,500])
# shallow=data.view()
# shallow[0]=10
# print("original:",data)
# print("copied:",shallow)

#deep copy
# import numpy as np
# data=np.array([100,200,300,400,500])
# deepcopy=data.copy()
# deepcopy[0]=10
# print("original:",data)
# print("copied:",deepcopy)

# import numpy as np
# arr=np.array([[98,99,1,2],[1,2,3,4]])
# print(np.sum(arr,axis=0))


import matplotlib.pyplot as plt
days=[1,2,3,4,5]
marks=[30,60,70,40,20]
plt.plot(days,marks)
plt.title("Student Marks",fontsize=20,color="red")
plt.xlabel("Days",fontsize=15,color="red")
plt.ylabel("Marks",fontsize=15,color="yellow")
plt.grid(True)
plt.show()