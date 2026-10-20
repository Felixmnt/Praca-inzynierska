import matplotlib.pyplot as plt
import numpy as np
import librosa as li
import librosa.display


PATH='Praca-inzynierska/Pics/'



def plot_mel(sig,fs):

    amp = li.feature.melspectrogram(y=sig, sr=fs, n_fft=1024, hop_length=256)
    amp_dB = li.power_to_db(amp, ref=np.max)

    li.display.specshow(amp_dB, sr=fs, hop_length=256, x_axis='time', y_axis='mel', cmap='viridis')
    plt.grid()
    plt.show()





