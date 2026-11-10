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

#init

#ctrate tract

sim_time=10


trakt=tr.Tract()

print(len(trakt.curr_area_func))

trakt.tract_len=17.5
trakt.get_fs()

glottis=sr.source_sig(0)
kell=sim.simulation_engine(trakt,sim_time)

trakt.params_x=[2.,3,6,8,14,15]
#trakt.params_x=[2.,4,6,8,10,12]
trakt.params_A=[1,6,3,2.,0.8,1]
trakt.params_n=[1,0.71,0.71,0.71]


#ar=trakt.calc_tract()
#raise SystemExit


trakt.reset()

kell.reset_P()
kell.get_ref_coefs()
#trakt.set_letter('a')
trakt.get_fs()
#tract should be as argument?

#plt.plot(trakt.curr_area_func)
plt.show()


kell.print_P()
print(trakt.fs)
srcc=np.zeros(kell.steps)
trakt.set_letter('a')
glottis.Open_time=0.07
glottis.Transition_time=0.54


def ref():
    fss=90

    a=0
    for i in range(0,kell.steps):
       #if((i//(glottis.Period0*trakt.fs)==0) and (a==1)):
       #    #change
       #    
       #   print("bbbb",i)            
       #   trakt.params_A=[0.9,9.4,2.5,0.3,1,1]

       #   a=0

       #if((i//(glottis.Period0*trakt.fs)==0) and (a==0)):
       #    #change
       #   print("aaaa",i)            

       #   trakt.params_A=[1.1,9.6,2.5,0.3,1,1]
       #   a=1
       #    
    
        src=glottis.Ros_src(i,trakt.fs)
        srcc[i]=src   
        kell.KL_solver(src,i)
        if(np.mod(i,int(kell.steps/9))==0000000):
            #glottis.Open_time+=0.1
            #glottis.Transition_time+=0.1
            print("fs",fss,"dupa",glottis.Period0)
            fss+=20
            glottis.Period0=1/fss
            #print("dupa",glottis.Transition_time)
            #print("dupa",glottis.Open_time)




ref()
def test():

    a=0
    trakt.params_x=[1.,2.5,14,16,17,18]
    trakt.params_A=[1,9.5,2.5,0.3,1,1]
    trakt.params_n=[-1,0.71,-0.41,-0.51]
    trakt.params_A=[1,9.5,2.5,0.3,1,1]

    trakt.reset()
     #trakt.get_fs()
    kell.get_ref_coefs()
    for i in range(1,kell.steps):

        #CALC TRACT
       
        
        #if(kell.steps*3/6<=i):
          #tract movement
        pr=np.mod(i,int(glottis.Period0*trakt.fs))
        if((pr ==0)and (a==1)):
           #change
          #print((glottis.Period0*trakt.fs))
          
          #print("bbbb",i)              
          trakt.params_A=[1.0,9.4,2.5,0.3,1,1]

          trakt.reset()
           #trakt.get_fs()
          kell.get_ref_coefs()
          #kell.reset_P()
          #print("a1",a)
          a=0

        elif(pr==0 and (a==0)):
           #change
          #print("aaaa",i)            

          #print("a0",a)
          
          #print((glottis.Period0*trakt.fs)) 
          trakt.params_A=[1.34,9.42,2.5,0.3,1,1]

          trakt.reset()
           #trakt.get_fs()
          kell.get_ref_coefs()
         # kell.reset_P()
          a=1

        if(int(kell.steps*2/6)==i):
            plt.plot(trakt.curr_area_func)
            plt.show()
            pass
        
        if(int(kell.steps*3/6)==i):
           #trakt.get_fs()
           #kell.get_ref_coefs()
           #kell.reset_P()
            print("now a been set")
            
            print(trakt.fs)
            #kell.print_P()

            #trakt.params_A=[1.0,4.4,2.5,0.3,1,0]

            trakt.reset()
             #trakt.get_fs()
            kell.get_ref_coefs()
            plt.plot(trakt.curr_area_func)
            plt.show()


        if(int(kell.steps*5/6)==i):
           #glottis.Open_time=0.08
           #glottis.Transition_time=0.5
            
           #trakt.params_x=[1.,2.5,14,16,17,18]
           #trakt.params_A=[1,9.5,2.5,0.3,1,1]
           #trakt.params_n=[-1,0.71,-0.41,-0.51]
           #trakt.reset()
           #trakt.get_fs()
           #kell.get_ref_coefs()
           #kell.reset_P()
            
            print(trakt.fs)
            #kell.print_P()
            #plt.plot(trakt.curr_area_func)
            #plt.show()

        src=glottis.Ros_src(i,trakt.fs)
        srcc[i]=src   
        kell.KL_solver(src,i)    
        #calc higher formants here


        if(int(kell.steps*4/6)==i):
             print(kell.out_sig[i])

#test()

#try to amplify higher formants

#filtered=sim.butter(kell.out_sig,trakt.fs,[1000,5000],"band")
#kell.out_sig[:]=filtered[:]+kell.out_sig[:]





sig=np.zeros(kell.steps)

p=kell.out_sig.copy()
p=p/np.mean(p)


#p_del=np.roll(kell.out_sig.copy(), shift=10)
#p_del=p_del+np.roll(kell.out_sig.copy(), shift=20)
#p_del=p_del+np.roll(kell.out_sig.copy(), shift=-50)

#p=p+p_del
if np.max(np.abs(p)) > 0:
    sig=p/np.max(np.abs(p))

pl.plot_sig_and_mel(sig,srcc,trakt.fs)
write("121hz_a_d100980.wav",int(trakt.fs),(sig*32767).astype(np.int16))

#gui=tk.Tk()
#gui.geometry("400x300")
#label=tk.Label(gui,text=f"param:{trakt.fs}")
#label.pack()
#slide1 = tk.Scale(gui, from_=0, to=200, tickinterval=1, command=lambda val: )
#slide1.pack()
#gui.mainloop()


