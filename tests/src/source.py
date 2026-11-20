import numpy as np
from scipy.io import wavfile
import matplotlib.pyplot as plt
from scipy.io.wavfile import write
import random

### Tu będą wszelkie parametry dodtyczące glottal signal, oraz same funkcje generujące source


#Open_rat=0.1# for rosenberg ratio pomiędzy fazą owarcia i fazą zamknięcia
#asym_ratio=0.05  #
#think whats going to change with time and needs to in func

#Amp=1#amplitude of gloattl signal
#Period0=1/200#  [s] okres pulsu
#Open_time=0.3#part of pulse period when glottis is open
#Transition_time=0.4#part of pulse period when glottis opens/closes

class source_sig:

    def __init__(self,model,amp,per0,O_tim,T_tim):

        self.Amp=amp#amplitude of gloattl signal
        self.Period0=per0#  [s] okres pulsu
        self.Open_time=O_tim#part of pulse period when glottis is open
        self.Transition_time=T_tim#part of pulse period when glottis opens/closes



        self.model=model#set lf/ros

    
    def Ros_src(self,t,fs):
        tp=t%(self.Period0*fs)
        To=self.Period0*fs*self.Open_time#time of period when glottis is open
        Too=To*self.Transition_time
        Tc=To*(1-self.Transition_time)#time of period when glottis is closing 

        if(tp<=Too):
            out=0.5*self.Amp*(1-np.cos(np.pi*tp/Too))
        elif(tp<=To):
            out=self.Amp*np.cos(np.pi*(tp-Too)/(2*Tc))
        else:
            out=0

        return out
    
    
asym_ratio=0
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





