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
import sounddevice as sd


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
rr=np.zeros(kell.steps)
'''
with open("configs/experiment.json", "r", encoding="utf-8") as exp:
    exp = j.load(exp)

for stp, inf in exp.items():
    
    let_inf=inf["letter"] 
'''

#def load_letters():




def band_pass(f0,bw,fs):

    norm_bw=2*np.pi*(bw/fs)

    norm_f0=2*np.pi*(f0/fs)
    
    alph=np.cos(norm_f0)
    beta=np.tan(norm_bw/2)

    g=beta/(1+beta)
    a1=-(2*alph)/(1+beta)
    a2=(1-beta)/(1+beta)

    return g,a1,a2






#analyze phoneme and ajust system
def set_rules(pho,trakt,source,kl):

    pass



def set_transition(pho1,pho2,trakt,source,kl):
    trakt.cosine_intep(pho1,pho2)
    

    trakt.calc_tract()
                









def chcek_event_type(event):


    if event.type == "whitespace":
       pass 
    elif event.type == "trans":
        #set path
        #set_transition()

        pass
    elif event.type == "letter":
        
        pass
        




def mai():

    pass
'''

parser:

    par.c:
    return to file [ohnemes and 

main loop:
    for cur in letterss:

        event_dur=cur_dur*fs

        chcek_event_type()#whitespace, letter, transtion between letters
        procces_event()#set proper values fro kl, src and tract 
       
        #variacbles:
        #src: noise/source ratio
        #kl:
        #trackt: if space between vovels calc path

        for i in range(event_dur):
            src[i]=ros
            update_f0
            
            if update_intervel:
                update trakt

            kl.sim(rec)
'''

glottis.get_noise_range(44e3)

def test():


    text="r"
    fs = 44100
    chunks = []
    Time = 0 
    for i in text:
        
        #lit = phoneme_lut.get(i)
        # print(lit)
        #time in sec
        #time_in_sec = lit.norm_dur*10**-2
        Time += time_in_sec
        
        
        
        




        rat = lit.noise_ratio  
        src = np.zeros(int(time_in_sec * fs))
        for e in range(int(time_in_sec * fs)):
            src[e]=ross.ratio_noise_sig(rat,i,fs)
        
        
        


        chunks.append(out)
    finale_out = np.concatenate(chunks)
    w.write_wav(finale_out, fs, "wszystko")
    print(Time)















def simm():




    #even idx: letters dura1tions, odd idx: durations of transitoins between them
   #sectoins_sec=[0.2,0.2,
   #              0.3,0.2,#y yi
   #              0.2,0.4,#i ia
   #              0.4,0.3,#a au
   #              2]#[1,0.99,2,0.59,2,0.59,2]#[0.2,0.05,.08,1.07,0.02,0.01,3]#,2.2,2]
   #sectoins_sec=[0.0,0.2,
   #              0.2,0.03,
   #              2,0.3]
   #sectoins_sec=[0.01,0.02,#y ya    0  1
   #              0.02,0.03,#a ak    2   3
   #              0.46,0.03# k kk1   4   5
   #              ,.05, 0.16 #k1 k1o  6  7
   #            , 0.1, 0.02  #  o or  8  9
   #            , 2.49, 2.5, # r rr1  10 11
   #              3.1]#r1             12
   #
    sectoins_sec=[1,2,1,1,1]
    #sectoins_sec=[1,1,1,1,1,1,1,1,1]
    #initial letters
    trakt.params_n=n["r"]#[0.1,0.1,0.1,0.1]#[0.1,10.99991,1.1,.4]
    trakt.params_A=A["r"]#[1.8,6.5,1.2,1.9,1.5,2.]#[2.3, 8.0, 0.5, 14.2, 3.6, 0.9]
    trakt.params_x=x["r"]#[1.1,3.1,13.3,15.8,16.2,17.5]#[2.1, 3.0, 11.4, 17.6, 19.6, 20.8]


    l1="r1"#"a"#"oː"#"l"#"øː"
    l2="f"#"k"#"l"
    l3="k1"#"oː"
    l4="oː"
    l5="r"
    l6="r1"
    parx=[x[l1],x[l2],x[l3],x[l4],x[l5],x[l6]]
    parA=[A[l1],A[l2],A[l3],A[l4],A[l5],A[l6]]
    parn=[n[l1],n[l2],n[l3],n[l4],n[l5],n[l6]]


    #kell.reset_P()
    kell.get_ref_coefs()

    update_state=False
    update_intervel=int(trakt.intp_dec*trakt.fs)


    
    
    ######vv  f0 stuff vv######

    # control parameters, time stamps and amplitude of every accent and phraze
    phrse_amp= np.array([0.2])
    accent_amp= np.array([.2])

    phrse_time= np.array([0.45])
    accent_times= np.array([0.6])
    


    #alph: angular freq phraze,  controls steapnes, and decrement of spike
    a=4.6
    #beta: angular freq accent, controls steapnes, and decrement of spike
    b=4.9
    #gamma:
    g=.8


    #f0_p=ff.f0_path(sim_time,a,b,g,trakt.fs)
    #f00=f0_p.get_f0(sim_time,accent_times,phrse_time,accent_amp,phrse_amp,glottis.Period0**-1)
    #f0_p.prepare_f0(trakt.intp_dec,f00)

    #plt.plot(f0_p.f0_func)
    #plt.show()

    ######^^  f0 stuff ^^######
    

    ######vv noise filter stuff vv######
    gm,a1,a2=band_pass(1500,1200,trakt.fs)

    ggm,aa1,aa2=band_pass(2000,4000,trakt.fs)

    ppsrc=0
    psr=0
    psrc=0
    ppr=0
    pr=0
    pcc=000
    src=000
    ppsrcc=0
    psrcc=0

    ######^^ noise filter stuff ^^######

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
                
                #hardcoced r position
                if(c==10):
                    trakt.path_for_r(parx[c-int(c/2)-1],parA[c-int(c/2)-1],parn[c-int(c/2)-1],sectoins_sec[c])
                    trakt.calc_tract()

                else:
                    trakt.cosine_intep(parx[c-int(c/2)-1],parA[c-int(c/2)-1],parn[c-int(c/2)-1],sectoins_sec[c])
                    trakt.calc_tract()
                

                xx = [x * 10 for x in trakt.params_x]
                if c>0:
                    plt.plot(xx,trakt.params_A, 'o')
                    plt.plot(trakt.analytical_area,label=f'c:{ c}')#trakt.params_n[0]}')
                    for z in range(6):
                        plt.plot(trakt.path_to_next_state_x[z]*10,trakt.path_to_next_state_A[z],'--')
            c+=1 # breakpoints at next timestops
            b=0


        #how often is area func and f0 updated 
        if update_intervel==0:
            #glottis.change_phase(trakt.intp_dec*f0_p.f0_func[int(i/trakt.intp_dec)])
            
            #glottis.change_phase(f00[i])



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
        src=glottis.Ros_src(i,trakt.fs)

        pccc=pcc
        pcc=src
        #src=(src-pccc)*ggm-aa1*psrcc-aa2*ppsrcc
        ppsrcc=psrcc
        psrcc=src





#k vvvvv
        if((np.sum(sectoins_sec[0:4]))*trakt.fs<=i<=np.sum(sectoins_sec[0:7])*trakt.fs):
           r=np.random.randn()*1*10**-4

           rr[i]=r*1*10**1
           dtime=((np.sum(sectoins_sec[0:4])-(np.sum(sectoins_sec[0:7])))*trakt.fs)
           #print(dtime)
           dt=(((np.sum(sectoins_sec[0:2]))*trakt.fs)-i)/dtime
           r=r*dt
            #src=(1-a)*(1*10**-4*random.random()*0.9)+psr*a
            #src=
            #src=(1*10**-4-0.69*psr)*5
           src+=(r-ppr)*gm-a1*psrc-a2*ppsrc
           #src=src*1*10**-2
           ppr=pr
           pr=r
           ppsrc=psrc
           psrc=src

        #first shor stage, burst of energ k:k1

        #then stbiliziation
     #  if(np.sum(sectoins_sec[0:7])*trakt.fs<i<=(np.sum(sectoins_sec[0:7])+0.2)*trakt.fs):
     #      #print((((np.sum(sectoins_sec[0:7])+0.3)*trakt.fs)-i)*10**-4)

     #      if(int(np.sum(sectoins_sec[0:7])*trakt.fs)+2==i):
     #         ppr=0
     #         pr=0
     #         ppsrc=0
     #         psrc=0
     #      
     #      r=np.random.randn()*1*10**-3

     #      #next section - current sampl(or sampls until next sec) used for damping
     #      dt=(((np.sum(sectoins_sec[0:7])+0.2)*trakt.fs)-i)
     #      
     #      #cur sample - prev section end (or sampls from prev sec) used for amplifing 
     #      dtb=i-(np.sum(sectoins_sec[0:7])*trakt.fs)


     #      rrr=(r-ppr)*gm-a1*psrc-a2*ppsrc
     #      ppr=pr
     #      pr=r
     #      ppsrc=psrc
     #      psrc=src


     #      #damp noise as it approaches end
     #      lk=(rrr)*dt

     #      #gradully amplify src as it approches end
     #      sr=(src)*dtb

            #src=(lk)
            #src=(rrr*10**-1)+sr*10**-1

            #src=(1-a)*(src)+psr*a
            #src=src-0.69*psr
            #src=src*10**-3
            #psr=src
            
#tvvvvvv

#       if(np.sum(sectoins_sec[0:9])*trakt.fs<i<=(np.sum(sectoins_sec[0:12]))*trakt.fs):
#           

#          if(int(np.sum(sectoins_sec[0:8])*trakt.fs)+2==i):
#              ppr=0
#              pr=0
#              ppsrc=0
#              psrc=0
#          r=np.random.randn()*1*10**-2

#          rr[i]=r*1*10**1
#          #src=(1-a)*(1*10**-4*random.random()*0.9)+psr*a
#          #src=
#          #src=(1*10**-4-0.69*psr)*5

#          if(np.sum(sectoins_sec[0:10])*trakt.fs<i):
#              #src=src*10
#              dtime=((np.sum(sectoins_sec[0:12])+0.02-(np.sum(sectoins_sec[0:10])))*trakt.fs)
#              #print(dtime)
#              dt=(((np.sum(sectoins_sec[0:12])+0.02)*trakt.fs)-i)/dtime
#              print(src)
#              src=r*dt
#          #cheat
#          if(np.sum(sectoins_sec[0:10])*trakt.fs<i<=(np.sum(sectoins_sec[0:11]))*trakt.fs):
#               src=r*10**-2
#          src=0.9*src*1*10**-3
#          #src=(r-ppr)*ggm-aa1*psrc-aa2*ppsrc
#          ppr=pr
#          pr=r
#          ppsrc=psrc
#          psrc=src







        srcc[i]=src
        kell.KL_solver(src,i)



#    print("cc",cnt)
    xx = [x * 10 for x in trakt.params_x]
    yy = [y * 1 for y in trakt.params_A]
    print("ta",trakt.params_A[:])
    #x,y=trakt.params_x[:]*100, trakt.params_A[:]*100
    plt.plot(trakt.analytical_area,label=f'c:11')
    plt.plot(xx,yy, 'o', color='red', label='points')
    #plt.plot(trakt.analytical_area)
    #plt.plot(trakt.curr_area_func)
    plt.legend()
    plt.grid()
    plt.show()
   # plt.plot(srcc)
    #plt.show()

#simm()







#cutoff above niquist
p=sim.butter(kell.out_sig.copy(),trakt.fs,trakt.fs/2-400,"lowpass")


plt.show()
p=kell.out_sig.copy()
p=p/np.mean(p)

if np.max(np.abs(p)) > 0:
    p=p/np.max(np.abs(p))
#pl.spectrum(rr[0:int(0.5*trakt.fs)],srcc[0:int(0.5*trakt.fs)],trakt.fs)
pl.plot_sig_and_mel(p,srcc,trakt.fs)
write("121hz_a_d100980.wav",int(trakt.fs),(p*32767).astype(np.int16))

