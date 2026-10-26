import numpy as np
import area_stuff as ar
air_dens=0.001204#g/cm3
sound_speed=35300#cm/s

#move to sim vv
noise=0#not sure if itll stay as parameter,chcek if we use noise currently

class Tract:

    #analytical_area=[0]
   # params_x[0]= x_lar = 2 cm   
   # params_x[1]= 
   # params_x[ ]
   # params_x[ ]
   # params_x[ ]
   # params_x[ ]
    fs=0
    tract_len=15#cm

    def __init__(self):
        
        self.sections_num=8#contrallable by user, only overwritten by set_letter
        
        self.curr_area_func=[self.sections_num]#area function which is currently used in sim
        #len(curr_area_func)
    

        self.ref_coefs=np.zeros(len(self.curr_area_func)-1)

        self.params_n=[0.]*4#wrapping exponent between ponints
        self.params_x=[0.]*6#position of control parameters , x e [0, len(tract)]
        self.params_A=[0.]*6#value(area) of control parameters A>0

        #(Hardcoded) długość przewodu krtaniowego= 2cm wysokość~ 1.5125 cm2 
        self.params_x[0]=2#cm
        self.params_A[0]=1.5125#cm
        
        #(Hardcoded) x_p zależny o od x_lar (d x_p/x_lar=1)
        self.params_x[1]=3.0948#cm
        
        #ostani parametr x==długość traktu
        self.params_x[5]=self.tract_len

        self.analytical_area=np.arange(0,self.tract_len,0.01,dtype=float)#analytical function to be discretized, output of calc_tract
        
        
        #initalize hardcoded parameters
        self.analytical_area[0:self.params_x[0]*100]=self.params_A[0]
        self.analytical_area[int(self.params_x[4]*100):int(self.params_x[5]*100)]=self.params_A[5]
        

    def get_fs(self):
        self.fs=(sound_speed*self.sections_num)/(2*self.tract_len)

    def reset(self):
        self.sections_num=len(self.curr_area_func)
        self.ref_coefs=np.zeros(len(self.curr_area_func)-1)

#vvvvv maybe should be part of kl sim class instead
    def get_ref_coefs(self):
        area_func_imp=np.zeros(len(self.curr_area_func),dtype=np.double)
        curr_area_func_np=np.array(self.curr_area_func)
        # Z=(rho*c)/A
        area_func_imp[:]=(sound_speed*air_dens)/curr_area_func_np[:]
        self.ref_coefs=np.zeros(len(self.curr_area_func)-1)


        #initialize reflections coef for all interfernces of sections using formula:
        #r=(Z(n+1)-Z(n))/(Z(n+1)+(n))
        #where Z: impedance
        self.ref_coefs[:]=(area_func_imp[1:]-area_func_imp[:-1])/(area_func_imp[1:]+area_func_imp[:-1])
    


    def set_letter(self,letter):
        if letter=='a':
            self.curr_area_func=ar.a
    
    #IN: semi-analytical areafunction
    #OUT: discretized to num of sections 
    def discretize(self):
        len_of_sec=int( self.analytical_area.shape[0]/self.sections_num )         
        print("fsdfd",self.sections_num ,"fsdfsdfa") 
        #make sure curr sections are updated
        #self.curr_area_func=np.
        
        for i in range(0,self.sections_num-1):
            self.curr_area_func[i]=np.mean(self.analytical_area[i*len_of_sec:(i+1)*len_of_sec])

        print(self.curr_area_func)
       # self.params_x[]
    
    #based on current track len, and amount of sections maps positions of control paramters to according sections
    
    def calc_tract(self):
        step=0.01
        stepp=100
        Area=np.arange(0,self.tract_len,step)#in cm e-3 precision
        #could cut out first and last section

        
        

        #       x_lar:x_p cast to idx
        print("sdf",self.params_x[0]*100,"rae",self.params_x[1]*100,)
        print(Area[int(self.params_x[0]*100):int(self.params_x[1]*100)].shape[0])
      

        #self.params_x[3]=-2.347-0.061*self.params_x[2]-2.052*self.params_x[3]*self.params_n[3]-0.159*self.params_A[3]+1.161*self.params_x[4]+0.143*self.params_x[2]*self.params_n[3]
        print("parm[3] p",self.params_x[3])


        #IF YOU USE THIS VERSION REMEBER TO REPLACE 1000 WITH 100
        

        #a1=np.linspace(0,1,Area[int(self.params_x[0]*1000):int(self.params_x[4]*1000)].shape[0])
        #Area[int(self.params_x[0]*1000+1):int(self.params_x[1]*1000+1)]=(((self.params_A[1]+self.params_A[0])/2)+((self.params_A[1]-self.params_A[0])/2))*np.cos(np.pi*((self.params_x[1]-a1[int(self.params_x[0]*1000):int(self.params_x[1]*1000)])/(self.params_x[1]-self.params_x[0]))**self.params_n[0])
      

        #a1=np.linspace(1,0,Area[int(self.params_x[1]*1000):int(self.params_x[2]*1000)].shape[0])
        #Area[int(self.params_x[1]*1000+1):int(self.params_x[2]*1000+1)]=(((self.params_A[2]+self.params_A[1])/2)+((self.params_A[2]-self.params_A[1])/2))*np.cos(np.pi*((self.params_x[2]-a1[int(self.params_x[1]*1000):int(self.params_x[2]*1000)])/(self.params_x[2]-self.params_x[1]))**self.params_n[1])
                                                                                                       
                                                                                                       
        #a1=np.linspace(0,1,Area[int(self.params_x[2]*1000):int(self.params_x[3]*1000)].shape[0])       
        #Area[int(self.params_x[2]*1000+1):int(self.params_x[3]*1000+1)]=(((self.params_A[3]+self.params_A[2])/2)+((self.params_A[3]-self.params_A[2])/2))*np.cos(np.pi*((self.params_x[3]-a1[int(self.params_x[2]*1000):int(self.params_x[3]*1000)])/(self.params_x[3]-self.params_x[2]))**self.params_n[2])
                                                                                                       
        #a1=np.linspace(1,0,Area[int(self.params_x[3]*1000):int(self.params_x[4]*1000)].shape[0])       
        #Area[int(self.params_x[3]*1000+1):int(self.params_x[4]*1000+1)]=(((self.params_A[4]+self.params_A[3])/2)+((self.params_A[4]-self.params_A[3])/2))*np.cos(np.pi*((self.params_x[4]-a1[int(self.params_x[4]*1000):int(self.params_x[4]*1000)])/(self.params_x[4]-self.params_x[3]))**self.params_n[3])

        x=np.linspace(0,15,Area.shape[0])

        #    
        #   aa=(((self.params_A[1]+self.params_A[0])/2)+((self.params_A[1]-self.params_A[0])/2))
        #   cinn=np.pi*(((self.params_x[1]-x[i])/(self.params_x[1]-self.params_x[0]))**self.params_n[0])
        #   cc=np.cos(cinn)

        #   Area[i]=aa*cc
                



        for i in range(0,Area.shape[0]):
            icm=i*step#i in cm
            #a1[i-int(self.params_x[0]*1000)] 
                #x_lar: x_p
            if(self.params_x[0]<=icm<self.params_x[1]):
               #pass
                self.analytical_area[i]=((self.params_A[1]+self.params_A[0])/2)+((self.params_A[1]-self.params_A[0])/2)*np.cos(np.pi*((self.params_x[1]-icm)/(self.params_x[1]-self.params_x[0])+0.00001)**self.params_n[0])    
            
            if(self.params_x[1]<=icm<=self.params_x[2]):
               #pass
                self.analytical_area[i]=((self.params_A[2]+self.params_A[1])/2)+((self.params_A[2]-self.params_A[1])/2)*np.cos(np.pi*((self.params_x[2]-icm)/(self.params_x[2]-self.params_x[1])+0.00001)**self.params_n[1])
            if(self.params_x[2]<=icm<=self.params_x[3]):
               #pass
                self.analytical_area[i]=((self.params_A[3]+self.params_A[2])/2)+((self.params_A[3]-self.params_A[2])/2)*np.cos(np.pi*((self.params_x[3]-icm)/(self.params_x[3]-self.params_x[2])+0.00001)**self.params_n[2])
            if(self.params_x[3]<=icm<=self.params_x[4]):
               #pass
                self.analytical_area[i]=((self.params_A[4]+self.params_A[3])/2)+((self.params_A[4]-self.params_A[3])/2)*np.cos(np.pi*((self.params_x[4]-icm)/(self.params_x[4]-self.params_x[3])+0.00001)**self.params_n[3])
            if self.analytical_area[i]<0:
                self.analytical_area[i]=0
           
        self.discretize()

        return self.analytical_area








    #x_a is determined by other parameters, so when change detected it should be recalculated
    def update_tract(self):
        pass
        



