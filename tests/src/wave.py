import numpy as np
import matplotlib.pyplot as plt


aaa=[0,1,2,3,4,5,6,7,8,9]


b=[0,1,2,3,4,5,6,7,8]



print(len(aaa[-2::-1]))
print(len(aaa[-1:0:-1]))


steps=60000

A=np.zeros(steps)
for i in range(0,steps):


    A[i]=np.sin((i/2000)*np.pi*400*2)



plt.plot(A)

plt.show()


