import numpy as np
from scipy.io import wavfile
import matplotlib.pyplot as plt
from scipy.io.wavfile import write
import random



class source_sig:

    def __init__(self,amp,per0,O_tim,T_tim):
        self.Amp=amp#amplitude of gloattl signal
        self.Period0=per0#  [s] okres pulsu
        self.Open_time=O_tim#part of pulse period when glottis is open
        self.Transition_time=T_tim#part of pulse period when glottis opens/closes

    
    def Ros_src(self,t,fs,dec,fl):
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

