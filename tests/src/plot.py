import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
import numpy as np
import librosa as li
import scipy.signal as si

PATH='Praca-inzynierska/Pics/'



def plot_sig_and_mel(sig,src,fs):

    amp=li.feature.melspectrogram(y=sig, sr=fs, n_fft=1024, hop_length=256)
    amp_dB=li.power_to_db(amp,ref=np.max)

    ampp=li.feature.melspectrogram(y=src, sr=fs, n_fft=1024, hop_length=256)
    amp_dBb=li.power_to_db(ampp,ref=np.max)

    plt.figure(figsize=(8, 10), layout='constrained')
    plt.subplot(2,1,1)
    plt.title(f"fs:{fs}Hz") 
    
    plt.grid()
    li.display.specshow(amp_dB, sr=fs, hop_length=256, x_axis='time', y_axis='mel', cmap='inferno')
    
    plt.gca().xaxis.set_major_locator(ticker.MultipleLocator(1.0))

    plt.subplot(2,1,2)
    li.display.specshow(amp_dBb, sr=fs, hop_length=256, x_axis='time', y_axis='mel', cmap='inferno')
    #plt.plot(sig)


    plt.show()


def spectrum(sig,sig2,fs):
    plt.figure(figsize=(8, 10), layout='constrained')
    
    plt.suptitle(f"fs {fs}")
    plt.subplot(2,1,1)
    plt.xlim(1, fs / 2)
    plt.magnitude_spectrum(sig,fs,scale='dB',linewidth=0.5)
    plt.title("oryiginal")

    plt.subplot(2,1,2)
    plt.xlim(1, fs / 2)
    plt.magnitude_spectrum(sig2,fs,scale='dB',linewidth=0.5)
    plt.title("filters", pad=2)
    plt.show()


def periodog(sig,qua8,fs):
    
    f, Pxx_spec = si.periodogram(sig, fs)
    plt.semilogy(f,Pxx_spec )
    plt.ylim([1e-7, 1e2])
    plt.xlabel('frequency [Hz]')
    plt.ylabel('PSD [V**2/Hz]')
    plt.show()



def plot_sig_and_mel_RT(sig,fs):

    amp=li.feature.melspectrogram(y=sig, sr=fs, n_fft=1024, hop_length=256)
    amp_dB=li.power_to_db(amp,ref=np.max)

    li.display.specshow(amp_dB, sr=fs, hop_length=256, x_axis='time', y_axis='mel', cmap='inferno')
    plt.grid()
    plt.show()



