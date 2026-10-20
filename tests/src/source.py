import numpy as np
from scipy.io import wavfile
import matplotlib.pyplot as plt
from scipy.io.wavfile import write
import random

### Tu będą wszelkie parametry dodtyczące glottal signal, oraz same funkcje generujące source


T0=1/100# [s] okres pulsu
Open_rat=0.1# for rosenberg ratio pomiędzy fazą owarcia i fazą zamknięcia
asym_ratio=0.05  #
#think whats going to change with time and needs to in func
def Ros_src(t,T0,Open_rat,fs,A):
    
    tp=t%(T0*fs)
    To=T0*fs*Open_rat#time of period when glottis is open
    Too=To*asym_ratio
    Tc=To*(1-asym_ratio)#time of period when glottis is closing 
    
    if(tp<=Too):
        out=0.5*A*(1-np.cos(np.pi*tp/Too))
    elif(tp<=To):
        out=A*np.cos(np.pi*(tp-Too)/(2*Tc))
    else:
        out=0

    return out





def LF_src():

    pass





