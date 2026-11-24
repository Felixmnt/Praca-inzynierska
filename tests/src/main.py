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
ouut = np.zeros(kell.steps)
'''
with open("configs/experiment.json", "r", encoding="utf-8") as exp:
    exp = j.load(exp)

for stp, inf in exp.items():
    
    let_inf=inf["letter"] 
'''

#def load_letters():




def simm():
    sectoins_sec=[0.2,0.05,.08,1.07,0.02,0.01,3]#,2.2,2]


    trakt.params_n=[0.1,10.99991,1.1,.4]
    paramsn_2=[0.1,10.99991,1.1,.4]

    trakt.params_A=[2.3, 8.0, 0.5, 14.2, 3.6, 0.9]
    pramasA_2=[1.3,6,0.9,6.2,3.,2.8]
    trakt.params_x=[2.1, 3.0, 11.4, 17.6, 19.6, 20.8]
    pramasx_2=     [2.0,3,8.6,13.2,16.4,17]


    paramsn_3=[1,0.61,0.71,0.71]

    pramasA_3=  [1.8,6.5,1.2,1.9,1.5,2.]#l
    pramasx_3=      [1.1,3.1,13.3,15.8,16.2,17.5]#l

    paramsn_4=[0.1,10.99991,1.1,.4]
    pramasA_4= [2.4, 11.4, 0.9, 2.9, 0.5, 0.8]
    pramasx_4=[2.2, 6.1, 13.8, 18.4, 19.5, 20.7]

    trakt.calc_tract()

    parx=[pramasx_2,pramasx_4,pramasx_3]
    parA=[pramasA_2,pramasA_4,pramasA_3]
    parn=[paramsn_2,paramsn_4,paramsn_3]

# kell.reset_P()
    kell.get_ref_coefs()

    update_state=False
    update_intervel=int(trakt.intp_dec*trakt.fs)

    c=1
    #plt.plot(trakt.analytical_area)
    #plt.show()
    cnt=0
    fl=0
    b=0
    tt=90
    for i in range(kell.steps):

        src=glottis.Ros_src(i,trakt.fs,trakt.intp_dec,update_intervel)
        srcc[i]=src
        kell.KL_solver(src,i)

        #set path for letter transistion
        if(i == int(np.sum(sectoins_sec[0:c])*int(trakt.fs)) and c < len(sectoins_sec) ):
            #plt.show()
            update_state= not update_state # when odd its time between letters-> update trakt
            if(update_state):
               # print(c)
                trakt.get_path_to_next_state(parx[c-int(c/2)-1],parA[c-int(c/2)-1],parn[c-int(c/2)-1],sectoins_sec[c])
                trakt.calc_tract()

                xx = [x * 10 for x in trakt.params_x]
                plt.plot(xx,trakt.params_A, 'o', color='blue')
                plt.plot(trakt.analytical_area,label=f'c:{c}')
                #plt.plot(trakt.curr_area_func)

            c+=1 # breakpoints at next timestops


            
            

            b=0
            #plt.show()
            #plt.plot(trakt.path_to_next_state_x[4],trakt.path_to_next_state_A)
            #print(trakt.path_to_next_state_x)
            #plt.plot(trakt.path_to_next_state)
            #set next znacznik for update_param()

           # update_param(i)
            #plt.plot(trakt.analytical_area)
            #plt.plot(trakt.curr_area_func)
            #print("b",b)

        if fl==1 and i//glottis.Period0==1:
           tt+=3*trakt.intp_dec
           #glottis.Period0=tt**-1
           fl=0

        if update_intervel==0:

            #print(glottis.Period0**-1)
            fl=1

            if(update_state and b<trakt.path_to_next_state_A[1].shape[0] ):
                for j in range(6):
                    #print(trakt.path_to_next_state_x[j][:])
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




    print("cc",cnt)
    xx = [x * 10 for x in trakt.params_x]
    yy = [y * 1 for y in trakt.params_A]
    print("ta",trakt.params_A[:])
    #x,y=trakt.params_x[:]*100, trakt.params_A[:]*100
    print(xx)

    plt.plot(xx,yy, 'o', color='red', label='points')
    plt.plot(trakt.analytical_area)
    #plt.plot(trakt.curr_area_func)
    plt.legend()
    plt.grid()
    plt.show()
   # plt.plot(srcc)
    #plt.show()

simm()









p=kell.out_sig.copy()
plt.show()


if np.max(np.abs(p)) > 0:
    p=p/np.max(np.abs(p))

pl.plot_sig_and_mel(p,srcc,trakt.fs)
write("121hz_a_d100980.wav",int(trakt.fs),(p*32767).astype(np.int16))

