import numpy as np
from scipy import signal as si 
import matplotlib.pyplot as plt
from scipy.io.wavfile import write
import plot as pl 
import tract as tr
import random
import area_stuff as ar
import source as sr
import tkinter as tk
import kl as sim
import json as j
import curves as ff
from area_stuff import *



##reading init configs from .jsons
with open("configs/init_config.json", "r", encoding="utf-8") as ini:
    ini = j.load(ini)

simm=ini["s"]
sim_time=simm["Sim_time"]

trr=ini["tr"]
trakt=tr.Tract(trr["Tract_len"],trr["num_sec"])

gl=ini["glottis"]
glottis=sr.source_sig(gl["Amp"],gl["F0"]**(-1),gl["O_t"],gl["T_t"])



trakt.get_fs()

kell=sim.simulation_engine(trakt,sim_time)
srcc=np.zeros(kell.steps)
ouut=np.zeros(kell.steps)
'''
with open("configs/experiment.json", "r", encoding="utf-8") as exp:
    exp = j.load(exp)

for stp, inf in exp.items():
    
    let_inf=inf["letter"] 
'''

#def load_letters():




def simm():




    #even idx: letters dura1tions, odd idx: durations of transitoins between them
    sectoins_sec=[0.2,0.2,
                  0.3,0.2,#y yi
                  0.2,0.4,#i ia
                  0.4,0.3,#a au
                  2]#[1,0.99,2,0.59,2,0.59,2]#[0.2,0.05,.08,1.07,0.02,0.01,3]#,2.2,2]

    #initial letters
    trakt.params_n=n["l"]#[0.1,0.1,0.1,0.1]#[0.1,10.99991,1.1,.4]
    trakt.params_A=A["l"]#[1.8,6.5,1.2,1.9,1.5,2.]#[2.3, 8.0, 0.5, 14.2, 3.6, 0.9]
    trakt.params_x=x["l"]#[1.1,3.1,13.3,15.8,16.2,17.5]#[2.1, 3.0, 11.4, 17.6, 19.6, 20.8]


    l1="ʏ"#"l"#"øː"
    l2="iː"#"l"
    l3="a"#"øː"
    l4="uː"
    parx=[x[l1],x[l2],x[l3],x[l4]]
    parA=[A[l1],A[l2],A[l3],A[l4]]
    parn=[n[l1],n[l2],n[l3],n[l4]]


    # kell.reset_P()
    kell.get_ref_coefs()

    update_state=False
    update_intervel=int(trakt.intp_dec*trakt.fs)


    
    
    ######  f0 stuff ######

    # control parameters, time stamps and amplitude of every accent and phraze
    phrse_amp= np.array([0.5])
    accent_amp= np.array([.5])

    phrse_time= np.array([0.05])
    accent_times= np.array([0.3,0.6])
    


    #alph: angular freq phraze,  controls steapnes, and decrement of spike
    a=1.6
    #beta: angular freq accent, controls steapnes, and decrement of spike
    b=0.9
    #gamma:
    g=.8


    f0_p=ff.f0_path(sim_time,a,b,g,trakt.fs)
    f00=f0_p.get_f0(sim_time,accent_times,phrse_time,accent_amp,phrse_amp,glottis.Period0**-1)
    f0_p.prepare_f0(trakt.intp_dec,f00)

    plt.plot(f0_p.f0_func)
    plt.show()

    ######  f0 stuff ######
    

    c=1
    #plt.plot(trakt.analytical_area)
    #plt.show()
    cnt=0
    b=0
    cm =1/2.54
    plt.figure(figsize=(20*cm,5*cm))
    for i in range(kell.steps):

           #set path for letter transistion
        if(i == int(np.sum(sectoins_sec[0:c])*int(trakt.fs)) and c < len(sectoins_sec) ):
            update_state= not update_state # when odd its time between letters-> update trakt

            if(update_state):
                trakt.cosine_intep(parx[c-int(c/2)-1],parA[c-int(c/2)-1],parn[c-int(c/2)-1],sectoins_sec[c])
                trakt.calc_tract()

                xx = [x * 10 for x in trakt.params_x]
                plt.plot(xx,trakt.params_A, 'o')
                plt.plot(trakt.analytical_area,label=f'c:{ c}')#trakt.params_n[0]}')
                for z in range(6):
                    plt.plot(trakt.path_to_next_state_x[z]*10,trakt.path_to_next_state_A[z],'--')
            c+=1 # breakpoints at next timestops
            b=0


        #how often is area func and f0 updated 
        if update_intervel==0:
            #glottis.change_phase(trakt.intp_dec*f0_p.f0_func[int(i/trakt.intp_dec)])
            
            glottis.change_phase(f00[i])



            if(update_state and b<trakt.path_to_next_state_A[1].shape[0] ):
                for j in range(6):
                    trakt.params_A[j]=trakt.path_to_next_state_A[j][b]
                    trakt.params_x[j]=trakt.path_to_next_state_x[j][b]
                    if j<4:
                        trakt.params_n[j]=trakt.path_to_next_state_n[j][b]

                trakt.calc_tract()
                kell.get_ref_coefs()
                b+=1

                cnt+=1
            update_intervel=int(trakt.intp_dec**(-1))
            #print(i)
        update_intervel-=1

        #basic simulation
        src=glottis.Ros_src(i,trakt.fs,trakt.intp_dec,update_intervel)
        srcc[i]=src
        kell.KL_solver(src,i)



    print("cc",cnt)
    xx = [x * 10 for x in trakt.params_x]
    yy = [y * 1 for y in trakt.params_A]
    print("ta",trakt.params_A[:])
    #x,y=trakt.params_x[:]*100, trakt.params_A[:]*100
    plt.plot(trakt.analytical_area,label=f'c:{ trakt.params_n[0]}')
    plt.plot(xx,yy, 'o', color='red', label='points')
    #plt.plot(trakt.analytical_area)
    #plt.plot(trakt.curr_area_func)
    plt.legend()
    plt.grid()
    plt.show()
   # plt.plot(srcc)
    #plt.show()

simm()








#cutoff above niquist
p=sim.butter(kell.out_sig.copy(),trakt.fs,trakt.fs/2-400,"lowpass")

plt.show()
p=kell.out_sig.copy()


if np.max(np.abs(p)) > 0:
    p=p/np.max(np.abs(p))

pl.plot_sig_and_mel(p,srcc,trakt.fs)
write("121hz_a_d100980.wav",int(trakt.fs),(p*32767).astype(np.int16))

