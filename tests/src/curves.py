import numpy as np
import matplotlib.pyplot as plt





class events:


    def __init__(self,ty,dur):
        self.fin_duration=dur
        self.event_type=ty#whitespace,transition between letters, letter
        


    #handling all event types:
    #whtespace: podaj zero do update int
    #trans lett: take next and prev lement from list and calc tract path, src path
    #letter if r,w : call path trans -> maybe r and w should be handeld as trans lett?




def ponemes_2_events(string):

    for i in string:

        #every other
        pass
#        if i == 'a':
            
            









class word_analyzer:


    #IN: word in string
    #OUT: duration of phnems and spaces betwwen them, accent sylabe
    #summed length of a word, and accent is needed for f0 estimation(based on fujisaki model)
    #length of individual phonems and transition between them is nedded to calculate tract movement
    #libary will be used for that
    def get_pehnomes_durations(self):
        pass


    def get_accent_and_phraze_times():

     pass

    #IN: previos phoneme and next poneme type letter

    def get_tract_paths(self,prev_lett,next_lett):

        #if 


        pass


#class for storing and calculating f0 fluctuation throughaout word/sentence
#used fujisaki model
#NOTE: cant have varying fs-> need to ajust kl if want to change trakt len during sim
class f0_path:
    #IN: sim_time, accent times adn durs, phraze times and durs
    def __init__(self,time,a,b,g,fs):
        self.f0_func=0 #store f0 path\
        #model paramteres
        self.alph=a
        self.beta=b
        self.gamma=g
        self.fs=fs
    

    #IN: time of sim, 1D array: phrazes timestamps, 2D array: accent timestamps, fb:base f0
    #OUT: 1d array: function of f0 throuhgt simulation time, length of func has to be synchroinzed with 
    # update period in simulation 
    def get_f0(self,sim_tim,accent_time,phrase_time,accent_amp,phraze_amp,Fb):
       
        #define accent and phrase functions
        Gp= lambda t: (self.alph**2)*t*np.exp(-self.alph*t)
        Ga= lambda t: np.minimum(self.gamma,1-(1+self.beta*t)*np.exp(-self.beta*t))


        clamp= lambda t: np.maximum(t,0.)

        #map time to samples
        ste=sim_tim*int(self.fs)
        time=np.linspace(0,sim_tim,ste)

        #map accent and phrases time stamps to fs
        accent_time_fs=accent_time#*self.fs
        phrase_time_fs=phrase_time#*self.fs
        
        
        accent_start=accent_time_fs[0::2].copy()
        accent_end=accent_time_fs[1::2].copy()
        
        #calculate phraze and accent functions
        GA=(accent_amp[:, np.newaxis]*Gp(clamp(time - phrase_time_fs[:, np.newaxis]))).sum(axis=0)
        GP=(phraze_amp[:, np.newaxis]*(Ga(clamp(time-accent_start[:,np.newaxis]))-Ga(clamp(time-accent_end[:,np.newaxis])))).sum(axis=0)
        
        #sum them with base f0
        f0_out=np.log(Fb)+GA+GP

        f0_out=np.exp(f0_out)
        plt.plot(f0_out)
        return f0_out


    #ajusts to sim step 
    def prepare_f0(self,dec,f0):
        
        self.f0_func=f0[::int(1/dec)]

def test():
    a=2
    b=3
    g=4

    #f0_p=f0_path(6,a,b,g,44100)





    aa = np.array([3., 4.5])#, 3, 4, 5, 6])
    bb= np.array([0.1])
    cc= np.array(len(aa))

    #f0_p.get_f0(6,aa,bb,100)

    ph=1
    ac=3


    #ll=(Gp(a[::]-b[:,np.newaxis])).sum(axis=0)











