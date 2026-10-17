import numpy as np
from scipy.io import wavfile
import matplotlib.pyplot as plt
from scipy.io.wavfile import write
import random
import source as sr

PATH_SOUND="Praca-inzynierska/sound/"
PATH_PICS="Praca-inzynierska/Pics/"


tubeSectionArea_incm2_A =  [0.56,0.62,0.66,0.78,
                          0.97,1.16,1.12,0.82,
                          0.55,0.45,0.37,0.29,
                          0.21,0.15,0.16,0.25,
                          0.34,0.43,0.54,0.61,
                          0.67,0.98,1.76,2.75,
                          3.52,4.08,4.74,5.61,
                          6.60,7.61,8.48,9.06,
                          9.29,9.26,9.06,8.64,
                          7.91,6.98,6.02,5.13,
                          4.55,4.52,4.71,4.72];


s = [
    0.49, 0.49, 0.63, 0.64, 0.83, 2.26, 2.51, 2.53, 2.77, 2.85,
    3.11, 3.42, 3.31, 3.69, 3.54, 3.74, 4.18, 4.56, 4.98, 5.23,
    5.18, 5.80, 5.67, 4.82, 4.39, 3.82, 2.89, 2.48, 1.81, 1.38,
    0.98, 0.57, 0.45, 0.34, 0.03, 0.001, 0.001, 0.001, 0.34, 2.13,
    1.96, 1.24, 0.76, 0.33, 0.377
]


air_dens=0.001204#g/cm3
sound_speed=34300#cm/s
fs=16e3#hz


def area2impedance(area_func,area_func_imp):
# Z=(rho*c)/A
    area_func=np.array(area_func)
    area_func_imp[:]=(sound_speed*air_dens)/area_func[:]



def init_tract(Z,r):
    #initialize reflections coef for all interfernces of sections using formula:
    #r=(Z(n+1)-Z(n))/(Z(n+1)+(n))
    #where Z: impedance
    r[:]=(Z[1:]-Z[:-1])/(Z[1:]+Z[:-1])


def get_steps(sim_time,section_len):
    time_per_setion=(section_len/sound_speed)
    return time_per_setion/sim_time






tract_len=44#change to read it from area function
size=10
Pf=np.zeros(tract_len)
Pb=np.zeros(tract_len)
Pft=np.zeros(tract_len)
Pbt=np.zeros(tract_len)
v=[0,0,0,0,0,0,0,0,0,0]#half timesteps


#two section




nt=1


tract=np.zeros(tract_len,dtype=np.double)


area2impedance(tubeSectionArea_incm2_A,tract)
#area2impedance(s,tract)

ref=np.zeros(tract_len-1,dtype=np.double)

#print(tract)
init_tract(tract,ref)


secs=4
steps=int(fs*secs)#proabobbly should change it to be dependent on tract length

src_T=fs*sr.T0


p=np.zeros(steps)



f0=90



print(len(ref))
print(len(Pf))
srcc=np.zeros(steps)



for i in range(0,steps):


    if(i<10000):
        pass

    #src=(random.random()) 
    #src=np.exp(-(i - 30.) * (i - 30.) / 100.)#np.sin(( 2*np.pi*f0*i  )/fs)
    #src=np.sin(( 2*np.pi*f0*i  )/fs)
    src=sr.Ros_src(i,sr.T0,sr.Open_rat,fs)
    srcc[i]=src
    Pft[1:]=Pf[:-1]*(1+ref[:])-Pb[1:]*ref[:]#update foward waves
    Pbt[:-1]=ref[:]*Pf[:-1]+(1-ref[:])*Pb[1:]
    
    Pbt[-1] =Pf[-1]*0.9


    Pft[0]=Pb[0]*0.99999+src
    #Pft[-20]=random.random()*0.7    #more lower freq
    #base of sz kinda sounds like y

    Pf=Pft.copy()
    Pb=Pbt.copy()



    p[i]=Pf[-1]#+Pb[-1]
    

#print(p[0:-1:100])

if np.max(np.abs(p)) > 0:
    p_n= p / np.max(np.abs(p))
else:
    p_n = p
p_n=p_n

#print((p_n[0:-1:10]*32767).astype(np.int16))
print(p_n[0:-1:100])

write("120hz_a_sin_noise_20.wav",int(fs),(p_n*32767).astype(np.int16))

#plt.plot(srcc)

print(p.shape[0])
plt.specgram(p_n,256,fs,scale='dB')

plt.grid()
plt.show()

