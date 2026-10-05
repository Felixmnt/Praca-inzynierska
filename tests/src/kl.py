import numpy as np
tubeSectionArea_incm2_A =  [0.56,0.62,0.66,0.78,
                          0.97,1.16,1.12,0.82,
                          0.55,0.45,0.37,0.29,
                          0.21,0.15,0.16,0.25,
                          0.34,0.43,0.54,0.61,
                          0.67,0.98,1.76,2.75,
                          3.52,4.08,4.74,5.61,
                          6.60,7.61,8.48,9.06,
                          9.29,9.26,9.06,8.64,
                          7.91,6.98,6.02,5.13,
                          4.55,4.52,4.71,4.72];


# so v and p how to mar in code which i tis -> by indexing? how to mark in code which is ahalf which is whole, how to keep track of space?
#esp for thosand points, how to keep track of irregural shapes
#how to track half time steps? is time just dimention?
#why half steps even?


air_dens=0.001204#g/cm3
sound_speed=34300#cm/s



def area2impedance(area_func,area_func_imp):
# Z=(rho*c)/A
    area_func=np.array(area_func)
    area_func_imp[:]=(sound_speed*air_dens)/area_func[:]

#print(tract)
#print(tubeSectionArea_incm2_A)


def init_tract(Z,r):
    #initialize reflections coef for all interfernces of sections using formula:
    #r=(Z(n+1)-Z(n))/(Z(n+1)+(n))
    #where Z: impedance
    r[:]=(Z[1:]-Z[:-1])/(Z[1:]+Z[:-1])


def get_steps(sim_time,section_len):
    time_per_setion=(section_len/sound_speed)
    return time_per_setion/sim_time


def sim(sim_time,coefs,inpt,outpt):

    #pressure p in section k equals:
    #


    pass








size=10
P=np.zeros(44)#full
v=[0,0,0,0,0,0,0,0,0,0]#half timesteps


#two section




#for i in range(0,)

pass
sim_time=5

nt=1
tract=np.zeros(44,dtype=np.double)


area2impedance(tubeSectionArea_incm2_A,tract)

ref=np.zeros(43,dtype=np.double)

#print(tract)
init_tract(tract,ref)

#print(ref)






