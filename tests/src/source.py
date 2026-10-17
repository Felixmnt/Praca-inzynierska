import numpy as np
from scipy.io import wavfile
import matplotlib.pyplot as plt
from scipy.io.wavfile import write
import random

### Tu będą wszelkie parametry dodtyczące glottal signal, oraz same funkcje generujące source


T0=1/400# [s] okres pulsu
Open_rat=0.5# for rosenberg ratio pomiędzy fazą owarcia i fazą zamknięcia


def LF_src():


    pass

#think whats going to change with time and needs to in func
def Ros_src(t,T0,Open_rat,fs):
    
    tp=t%(T0*fs)
    To=T0*Open_rat#time of period when glottis is open
    Tc=T0*(1-Open_rat)#time of period when glottis is closed 


    if(tp<=To*fs):
        out=0.5*(1-np.cos(np.pi*tp/Tc))
    elif(tp>=To*fs):
        out=np.cos(np.pi*(tp-To)/(2*Tc))
    else:
        out=0

    return out








