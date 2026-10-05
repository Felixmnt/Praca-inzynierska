import numpy as np
import kwave as k
from kwave import *
from kwave.kgrid import kWaveGrid
from kwave.kmedium import kWaveMedium 
from kwave.ksource import kSource 
from kwave.ksensor import kSensor
from kwave.kspaceFirstOrder import kspaceFirstOrder
import matplotlib.pyplot as plt
#3 STEPS


#1. CReate GRID

#mikrometr : 10^-6 metra
#2D grid:: 2cm x 2cm spece with 100ym res
Nx,Ny = 1000, 200  #200 x 200 grid points
dx, dy = 100e-6,100e-6 #100 mum spacing

grid= kWaveGrid([Nx,Ny], [dx, dy])
# Nt - liczba kroków (int), dt - krok czasowy w sekundach (float)
grid.setTime(Nt=2000, dt=1e-8) 

# print(grid.N)
#DEFINE MEDIUM

medium=kWaveMedium(
    sound_speed=343,#m/s
    density=1225 #kg/m^3
)


#CREATE SOURCE

# Create initial pressure distribution (photoacoustic-style)
source=kSource()

x_pos=grid.x_vec
y_pos=grid.y_vec
# print(grid.x_vec)
X,Y=np.meshgrid(x_pos,y_pos,indexing='ij')#matrix indexing  i:wiersze j:kolumny

rad=2e-3 #2 mm
center_x,center_y=0,0
# print(X,"\n")
# print(Y)
init_pressure=np.zeros(grid.N)#N stores list of axis [x,y,z] map pressure of all points in 2x2cm to 0
mask= (X-(center_x-(0.05)))**2+(Y-center_y)**2 <= rad**2 #get space of point in center
# print(mask)
init_pressure[mask]= 100e3 #10kPa #init pressure in center to 10 kPa

source.p0=init_pressure



#SENSORS

sensor_mask = np.zeros(grid.N)#map all pos of sim
# sensor_mask[0, :] = 1     # Top edge
# sensor_mask[-1, :] = 1    # Bottom edge W PYTHONIE IDX -1 TO OSTATNI ELEMENT
sensor_mask[0, :] = 1     # Left edge
# sensor_mask[:, -1] = 1    # Right edge

sensor = kSensor(mask=sensor_mask, record=['p'])


sensor_data = kspaceFirstOrder(
    grid, medium, source, sensor,
    pml_inside=False,
    quiet=True)










plt.figure(figsize=(10, 6))
#plt.imshow(sensor_data['p'], aspect='auto', extent=[
#    0, grid.Nt * grid.dt * 1e6,  # Time in μs
#    0, sensor_data['p'].shape[0]  # Sensor number
#])
plt.xlabel('Time (μs)')
plt.ylabel('Sensor Number')
plt.title('Recorded Pressure at Boundary Sensors')
plt.colorbar(label='Pressure (Pa)')
plt.show()

