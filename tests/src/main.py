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

sim_time=3


trakt=tr.Tract()

trakt.set_letter('a')
trakt.reset()
print(len(trakt.curr_area_func))
trakt.tract_len=15
trakt.get_fs()
trakt.get_ref_coefs()
glottis=sr.source_sig(0)
kell=sim.simulation_engine(trakt,sim_time)

trakt.params_x=[2.,3,6,8,14,15]
#trakt.params_x=[2.,4,6,8,10,12]
trakt.params_A=[1,6,3,-4.,0.8,2]
trakt.params_n=[1,0.71,0.71,0.71]


ar=trakt.calc_tract()
plt.plot(trakt.curr_area_func)
plt.show()
raise SystemExit
#tract should be as argument?
for i in range(0,kell.steps):

    src=glottis.Ros_src(i,trakt.fs)
    kell.KL_solver(src,i)    








sig=np.zeros(kell.steps)

p=kell.out_sig.copy()
if np.max(np.abs(p)) > 0:
    sig=p/np.max(np.abs(p))

pl.plot_sig_and_mel(sig,trakt.fs)
write("120hz_a_sin_noise_20.wav",int(trakt.fs),(sig*32767).astype(np.int16))

#gui=tk.Tk()
#gui.geometry("400x300")
#label=tk.Label(gui,text=f"param:{trakt.fs}")
#label.pack()
#slide1 = tk.Scale(gui, from_=0, to=200, tickinterval=1, command=lambda val: )
#slide1.pack()
#gui.mainloop()


