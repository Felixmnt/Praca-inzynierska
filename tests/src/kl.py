import numpy as np
from scipy import signal as si 
import matplotlib.pyplot as plt
from scipy.io.wavfile import write
import plot as pl
import random
import area_stuff as ar
import source as sr
import tract as tr

PATH_SOUND="Praca-inzynierska/sound/"
PATH_PICS="Praca-inzynierska/Pics/"




def butter(signal,fs,cutf,type):

    c1,c2=si.butter(N=4,Wn=cutf,fs=fs,btype=type)
    return si.filtfilt(c1,c2,signal)







class simulation_engine:



    def __init__(self,trakt,sim_time):
        self.trakt_sim=trakt
        self.section_num=trakt.sections_num
        
        print("simmkdsak",self.section_num)
        self.sim_time=sim_time
        self.steps=int(self.trakt_sim.fs)*sim_time
        self.out_sig=np.zeros(self.steps)
        self.Pf=np.zeros(self.section_num)
        self.Pb=np.zeros(self.section_num)
        self.Pft=np.zeros(self.section_num)
        self.Pbt=np.zeros(self.section_num)

        #make some buffering system ig
        self.out_sig=np.zeros(self.steps)


    #IN: glottal_source(update in real time)
    #OUT: raw_tract_signal
    def KL_solver(self,src,i):


        self.Pft[0]=self.Pb[0]*0.85+src
        
        print("dafA",len(self.trakt_sim.ref_coefs))
        print("pff",len(self.Pf))
        

        self.Pft[1:]=self.Pf[:-1]*(1+self.trakt_sim.ref_coefs[:])-self.Pb[1:]*self.trakt_sim.ref_coefs[:]#update foward waves
        self.Pbt[:-1]=self.trakt_sim.ref_coefs[:]*self.Pf[:-1]+(1-self.trakt_sim.ref_coefs[:])*self.Pb[1:]
        
        #lip reflection of foward wave
        self.Pbt[-1] =self.Pf[-1]*-0.75

        #adding noise foe frcitive(will be replaced with something better)
        if 1==0:
            self.Pft[-14]*=random.random()*0.7   


        #damiping
        self.Pf=self.Pft.copy()*0.999
        self.Pb=self.Pbt.copy()*0.999

        self.out_sig[i]=self.Pf[-1]#+self.Pb[-1]










