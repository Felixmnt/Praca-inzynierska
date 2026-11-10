import numpy as np
from scipy import signal as si
import matplotlib.pyplot as plt
from scipy.io.wavfile import write, read
import random
import plot as pl
import os

script_dir= os.path.dirname(os.path.abspath(__file__))
rec_path = os.path.join(script_dir, "..", "..", "sound", "recordings")
syt_path = os.path.join(script_dir, "..", "..", "sound")

file='/best_a_so_far.wav'#'/a_high.wav'


rec_path = os.path.normpath(rec_path)
syt_path = os.path.normpath(syt_path)

path=syt_path

def read_wav(file,MS):

    fs,sound=read(file)
    num_sampl=sound.shape[0]
    sound_time=num_sampl/fs
        
    return sound,fs,sound_time



rec_sig,rec_fs,rec_time=read_wav((path+file),0)

rec_sig=rec_sig/32767

if np.max(np.abs(rec_sig)) > 0:
    sig=rec_sig/np.max(np.abs(rec_sig))



pl.plot_sig_and_mel_RT(rec_sig,rec_fs)


