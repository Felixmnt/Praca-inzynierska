import matplotlib.pyplot as plt
import numpy as np

#init: grid

sound_speed_air=1#m/s
#when sound speed<1 nan occurs
iv=1/sound_speed_air
sound_speed_model=2000#later check


CFL=0.9

size=0.3#m
dx=0.001#m


sim_dur=5#s


#dt=(dx*CFL)/sound_speed_air#calc dt so cfl is satisfied

dt=(dx)/sound_speed_air

steps_x=(int)(size/dx)
steps_t=(int)(sim_dur/dt )#num of steps

H=np.zeros(steps_x,dtype=np.double)
E=np.zeros(steps_x,dtype=np.double)

rec=np.zeros((steps_t,steps_x),dtype=float)

t= np.arange(0,steps_t,1)

print("stepsx:",steps_x)
print("stepst:",steps_t)
print("CFL:",CFL)


source_time=0.2#s  how long add source

for q in range(0,steps_t):
    
    #H[steps_x-1]=H[steps_x-2]
    #for m in range(0,steps_x-1):
    H[:-1]=H[:-1]+(E[1:]-E[:-1])*((dt)/dx*(sound_speed_air))
    #    H[steps_x-1]=H[steps_x-1]
    
    #H[49]-=
    #E[0]=E[1]
    #for m in range(1,steps_x):
    E[1:]=E[1:]+(H[1:]-H[:-1])*(( dt )/dx)*(sound_speed_air)
    
    #simple boundry condition
    E[-1]=0
    E[0]=0

    #add source
    if(q<steps_t*source_time):
        E[20]+= 0.1 * np.sin(2 * np.pi * 50 * (q * dt))#10#np.exp(-(q*dt - 30.) * (q*dt - 30.) / 100.)
    
    rec[q]=H[:]

#    print(H[100])
print(rec)
print("stepsx:",steps_x)
print("stepst:",steps_t)
print("CFL:",CFL)
print("rec1 rec0",rec.shape[1],rec.shape[0])

x=np.arange(rec.shape[1])
y=np.arange(rec.shape[0])

z=rec

fig,ax=plt.subplots()
plt.title("1D wave simulation FDTD")
plt.ylabel("time")
plt.xlabel("space")
plt.pcolormesh(x, y, rec,shading='auto')
#ax.plot(t,rec)
#ax.grid()
plt.show()



