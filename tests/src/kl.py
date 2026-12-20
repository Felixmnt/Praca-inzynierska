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
        self.ref_coefs=np.zeros(self.section_num-1)#np.zeros(len(self.curr_area_func)-1)
        #self.ref_coefs=np.zeros(len(self.curr_area_func)-1)
        
        #print("simmkdsak",self.section_num)
        self.sim_time=sim_time
        self.steps=int(self.trakt_sim.fs)*sim_time
        #self.out_sig=np.zeros(self.steps)


        self.Pf=np.zeros(self.section_num)
        self.Pb=np.zeros(self.section_num)
        self.Pft=np.zeros(self.section_num)
        self.Pbt=np.zeros(self.section_num)

        #make some buffering system ig
        self.out_sig=np.zeros(self.steps)
        self.Pfpr=0#np.zeros(self.section_num)
        self.Pbpr=0#np.zeros(self.section_num)


    def reset_P(self):
        self.Pf.fill(00.)
        self.Pb.fill(00.)
        self.Pf.fill(00.)
        self.Pb.fill(00.)
    

    def print_P(self):
       print("Plen:",len( self.Pf))
       print(len(self.Pb))
       print(len(self.Pft))
       print(len(self.Pbt))
       print("ref_len:",len( self.ref_coefs))
       print("Pf:", self.Pf)
       print("ref:",self.ref_coefs)

    def get_ref_coefs(self):
        area_func_imp=np.zeros(len(self.trakt_sim.curr_area_func),dtype=np.double)
        #added small num to prevent /0
        curr_area_func_np=np.array(self.trakt_sim.curr_area_func)+0.0000000000000000000001
        # Z=(rho*c)/A
        area_func_imp[:]=(tr.sound_speed*tr.air_dens)/curr_area_func_np[:]
        #self.ref_coefs=np.zeros(len(self.trakt_sim.curr_area_func)-1)


        #initialize reflections coef for all interfernces of sections using formula:
        #r=(Z(n+1)-Z(n))/(Z(n+1)+(n))
        #where Z: impedance
        self.ref_coefs[:]=(area_func_imp[1:]-area_func_imp[:-1])/(area_func_imp[1:]+area_func_imp[:-1])




    prev_lip=0.
    #IN: glottal_source, curr_area_func
    #OUT: raw_tract_signal

    fl=0
    def KL_solver(self,src,i):


        if i==100000:
            pass
        zero_idx =np.flatnonzero(self.trakt_sim.curr_area_func<=0.01)
        if zero_idx.size>0 and self.fl==0:
            #src=0.9*10**-4
            self.reset_P()
            self.fl=1

        self.Pft[0]=self.Pb[0]*0.97+src#*1100
        
        
            #self.Pft[0]=1#random.random()*0.9   

        self.Pft[1:]=self.Pf[:-1]*np.sqrt(1-self.ref_coefs[:]**2)-self.Pb[1:]*self.ref_coefs[:]#update foward waves
        self.Pbt[:-1]=self.ref_coefs[:]*self.Pf[:-1]+np.sqrt(1-self.ref_coefs[:]**2)*self.Pb[1:]
        
        #lip reflection of foward wave
        self.Pbt[-1] =self.Pf[-1]*-0.85

        #adding noise foe frcitive(will be replaced with something better)
    
            #self.Pft[zero_idx[0]-1]*=random.random()*0.2   


        #x= self.Pft
        #self.Pft=x-0.1*x*abs(x)
        #damiping
        self.Pf=self.Pft.copy()*0.999
        self.Pb=self.Pbt.copy()*0.999

        #lowpass
        a=0.90
        self.Pf[-1]=(1-a)*self.Pf[-1]+self.Pfpr*a
        self.Pb[-1]=(1-a)*self.Pb[-1]+self.Pbpr*a
        
        self.Pfpr=self.Pf[-1]
        self.Pbpr=self.Pb[-1]

        self.out_sig[i]=(self.Pf[-1]+self.Pb[-1])-0.59*self.prev_lip
        self.prev_lip=self.Pf[-1]+self.Pb[-1]

        return self.Pf[-1]








