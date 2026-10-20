import numpy as np
from scipy import signal as si 
import matplotlib.pyplot as plt
from scipy.io.wavfile import write
import plot as pl
import random
import area_stuff as ar
import source as sr

PATH_SOUND="Praca-inzynierska/sound/"
PATH_PICS="Praca-inzynierska/Pics/"



air_dens=0.001204#g/cm3
sound_speed=35300#cm/s
#fs=16e3#hz

def butter(signal,fs,cutf,type):

    c1,c2=si.butter(N=4,Wn=cutf,fs=fs,btype=type)
    return si.filtfilt(c1,c2,signal)



def area2impedance(area_func,area_func_imp):
# Z=(rho*c)/A
    area_func=np.array(area_func)
    area_func_imp[:]=(sound_speed*air_dens)/area_func[:]



def init_tract(Z,r):
    #initialize reflections coef for all interfernces of sections using formula:
    #r=(Z(n+1)-Z(n))/(Z(n+1)+(n))
    #where Z: impedance
    r[:]=(Z[1:]-Z[:-1])/(Z[1:]+Z[:-1])







cur_letter=ar.a

sections_num=len(cur_letter)
tract_len=17.5#cm
section_len=tract_len/sections_num#cm

section_time=section_len/sound_speed
fs=(sound_speed*sections_num)/(2*tract_len)

print("fs:",fs)
#fs=11100
Pf=np.zeros(sections_num)
Pb=np.zeros(sections_num)
Pft=np.zeros(sections_num)
Pbt=np.zeros(sections_num)







tract=np.zeros(sections_num,dtype=np.double)


area2impedance(cur_letter,tract)

ref=np.zeros(sections_num-1,dtype=np.double)
#print(tract)



init_tract(tract,ref)

ref_tmp=ref.copy()

secs=4
steps=int(fs)*secs
#src_T=fs*sr.T0


p=np.zeros(steps)



#f0=140



print(len(ref))
print(len(Pf))
srcc=np.zeros(steps)

print(ref_tmp)

#ref_chnage= np.zeros(ref.shape[0],dtype=np.double)
rng = np.random.default_rng()


for i in range(0,steps):

    #src=(random.random()) 
    #src=np.exp(-(i - 30.) * (i - 30.) / 100.)#np.sin(( 2*np.pi*f0*i  )/fs)

    #sr.T0=

   # sr.Open_rat=random.randrange(1,15,1)*(10**-2)
    A=np.cos((i/fs)*np.pi*(1/2000)*2)#np.abs(i%40000-20000/40000)
    
    src=sr.Ros_src(i,sr.T0,sr.Open_rat,fs,A)
    
    srcc[i]=src

    #ref_change=rng.uniform(-0.000, 0.000, size=ref.shape[0]//2)
    #ref_tmp[:ref.shape[0]//2]=ref[:ref.shape[0]//2]+ref_change 

    #src+ back wave reflected from glottis
    Pft[0]=Pb[0]*0.85+src
    
    Pft[1:]=Pf[:-1]*(1+ref_tmp[:])-Pb[1:]*ref_tmp[:]#update foward waves
    Pbt[:-1]=ref_tmp[:]*Pf[:-1]+(1-ref_tmp[:])*Pb[1:]
    
    #lip reflection of foward wave
    Pbt[-1] =Pf[-1]*-0.75

    #-11: szcelina dla sz
    #a=random.randrange(0,1)
    #Pft[-14]*=random.random()*0.7    #more lower freq
    #base of sz kinda sounds like y


    #damiping
    Pf=Pft.copy()*0.999
    Pb=Pbt.copy()*0.999

    p[i]=Pf[-1]#+Pb[-1]
    

#print(p[0:-1:100])


if np.max(np.abs(p)) > 0:
    p_n=p/np.max(np.abs(p))
else:
    p_n=p
p_n=p_n

#print((p_n[0:-1:10]*32767).astype(np.int16))
#print(p_n[0:-1:10])
#print("pn",len(p_n))


#p_n=butter(p_n,fs,5000,'low')


#plt.plot(srcc)

write("120hz_a_sin_noise_20.wav",int(fs),(p_n*32767).astype(np.int16))


#plt.plot(srcc)
print(p.shape[0])
#plt.specgram(srcc,256,fs,scale='dB')
#plt.ylim(100,fs/2)

pl.plot_mel(p_n,fs)
#plt.specgram(p_n,256,fs,scale='dB')
#plt.magnitude_spectrum(p_n,fs,scale='dB')

#plt.grid()
#plt.show()

