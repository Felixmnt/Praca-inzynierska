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

    def __init__(self,tr_len,sec_num):
       
        self.sections_num=sec_num#contrallable by user, only overwritten by set_letter
        self.curr_area_func=np.zeros(self.sections_num)#area function which is currently used in sim
        #len(curr_area_func)
        self.tract_len=tr_len#cm
        self.fs=(sound_speed*self.sections_num)/(2*self.tract_len)
        


        #===Ustawianie parametrów geometrii traktu===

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
        
        
        # === incjalizacje funkcji przekroju ===

        #initalize hardcoded parameters
        self.analytical_area[0:self.params_x[0]*100]=self.params_A[0]
        self.analytical_area[int(self.params_x[4]*100):int(self.params_x[5]*100)]=self.params_A[5]
       



        #====== movement/interpolation parameters========
        self.intp_dec=1/1#step
        self.arr: np.ndarray = np.empty(0, dtype=np.float64)
        self.path_to_next_state_A=np.empty(6,dtype=object)
        self.path_to_next_state_x=np.empty(6,dtype=object)
        self.path_to_next_state_n=np.empty(4,dtype=object)




    def get_fs(self):
        self.fs=(sound_speed*self.sections_num)/(2*self.tract_len)

    def reset(self):
        
        self.calc_tract()

        #self.get_fs()

#vvvvv maybe should be part of kl sim class instead
    


    def set_letter(self,letter):
        if letter=='a':
            self.curr_area_func=ar.a

        if letter=='s':
            self.curr_area_func=ar.s
        self.sections_num=len(self.curr_area_func)
        




    #IN: semi-analytical areafunction
    #OUT: discretized to num of sections 
    def discretize(self):
        len_of_sec=int(self.analytical_area.shape[0]/self.sections_num )         
        #print("fsdfd",self.sections_num ,"fsdfsdfa") 
        #make sure curr sections are updated
        #self.curr_area_func=np.
        
        for i in range(0,self.sections_num-1):
            self.curr_area_func[i]=np.mean(self.analytical_area[i*len_of_sec:(i+1)*len_of_sec])
        self.curr_area_func[-1]=self.analytical_area[-1]
        #print(self.curr_area_func)
        #self.params_x[]
    
    #based on current track len, and amount of sections maps positions of control paramters to according sections
    
    step=0.1
    def calc_tract(self):
        stepp=100
        self.analytical_area=np.arange(0,self.tract_len,self.step)#in cm e-3 precision
        #could cut out first and last section

        
        self.get_fs()
        

        #       x_lar:x_p cast to idx
        #print("sdf",self.params_x[0]*100,"rae",self.params_x[1]*100,)
        #print(Area[int(self.params_x[0]*100):int(self.params_x[1]*100)].shape[0])
      

        #self.params_x[3]=-2.347-0.061*self.params_x[2]-2.052*self.params_x[3]*self.params_n[3]-0.159*self.params_A[3]+1.161*self.params_x[4]+0.143*self.params_x[2]*self.params_n[3]
        #print("parm[3] p",self.params_x[3])


        #IF YOU USE THIS VERSION REMEBER TO REPLACE 1000 WITH 100
        

        #a1=np.linspace(0,1,Area[int(self.params_x[0]*1000):int(self.params_x[4]*1000)].shape[0])
        #Area[int(self.params_x[0]*1000+1):int(self.params_x[1]*1000+1)]=(((self.params_A[1]+self.params_A[0])/2)+((self.params_A[1]-self.params_A[0])/2))*np.cos(np.pi*((self.params_x[1]-a1[int(self.params_x[0]*1000):int(self.params_x[1]*1000)])/(self.params_x[1]-self.params_x[0]))**self.params_n[0])
      

        #a1=np.linspace(1,0,Area[int(self.params_x[1]*1000):int(self.params_x[2]*1000)].shape[0])
        #Area[int(self.params_x[1]*1000+1):int(self.params_x[2]*1000+1)]=(((self.params_A[2]+self.params_A[1])/2)+((self.params_A[2]-self.params_A[1])/2))*np.cos(np.pi*((self.params_x[2]-a1[int(self.params_x[1]*1000):int(self.params_x[2]*1000)])/(self.params_x[2]-self.params_x[1]))**self.params_n[1])
                                                                                                       
                                                                                                       
        #a1=np.linspace(0,1,Area[int(self.params_x[2]*1000):int(self.params_x[3]*1000)].shape[0])       
        #Area[int(self.params_x[2]*1000+1):int(self.params_x[3]*1000+1)]=(((self.params_A[3]+self.params_A[2])/2)+((self.params_A[3]-self.params_A[2])/2))*np.cos(np.pi*((self.params_x[3]-a1[int(self.params_x[2]*1000):int(self.params_x[3]*1000)])/(self.params_x[3]-self.params_x[2]))**self.params_n[2])
                                                                                                       
        #a1=np.linspace(1,0,Area[int(self.params_x[3]*1000):int(self.params_x[4]*1000)].shape[0])       
        #Area[int(self.params_x[3]*1000+1):int(self.params_x[4]*1000+1)]=(((self.params_A[4]+self.params_A[3])/2)+((self.params_A[4]-self.params_A[3])/2))*np.cos(np.pi*((self.params_x[4]-a1[int(self.params_x[4]*1000):int(self.params_x[4]*1000)])/(self.params_x[4]-self.params_x[3]))**self.params_n[3])

        #x=np.linspace(0,15,Area.shape[0])

        #    
        #   aa=(((self.params_A[1]+self.params_A[0])/2)+((self.params_A[1]-self.params_A[0])/2))
        #   cinn=np.pi*(((self.params_x[1]-x[i])/(self.params_x[1]-self.params_x[0]))**self.params_n[0])
        #   cc=np.cos(cinn)

                

        eps=0.00000001

        for i in range(0,self.analytical_area.shape[0]):
            icm=i*self.step#i in cm
            #a1[i-int(self.params_x[0]*1000)] 
                #x_lar: x_p
            if(icm<self.params_x[0]):
                self.analytical_area[i]=self.params_A[0]
            if(self.params_x[0]<=icm<self.params_x[1]):
               #pass
                self.analytical_area[i]=((self.params_A[1]+self.params_A[0])/2)+((self.params_A[1]-self.params_A[0])/2)*np.cos(np.pi*((self.params_x[1]-icm)/(self.params_x[1]-self.params_x[0]+eps)+eps)**self.params_n[0])    
            
            if(self.params_x[1]<=icm<=self.params_x[2]):
               #pass
                self.analytical_area[i]=((self.params_A[2]+self.params_A[1])/2)+((self.params_A[2]-self.params_A[1])/2)*np.cos(np.pi*((self.params_x[2]-icm)/(self.params_x[2]-self.params_x[1]+eps)+eps)**self.params_n[1])
            if(self.params_x[2]<=icm<=self.params_x[3]):
               #pass
                self.analytical_area[i]=((self.params_A[3]+self.params_A[2])/2)+((self.params_A[3]-self.params_A[2])/2)*np.cos(np.pi*((self.params_x[3]-icm)/(self.params_x[3]-self.params_x[2]+eps)+eps)**self.params_n[2])
            if(self.params_x[3]<=icm<=self.params_x[4]):
               #pass
                self.analytical_area[i]=((self.params_A[4]+self.params_A[3])/2)+((self.params_A[4]-self.params_A[3])/2)*np.cos(np.pi*((self.params_x[4]-icm)/(self.params_x[4]-self.params_x[3]+eps)+eps)**self.params_n[3])
            if(icm>self.params_x[4]):
                self.analytical_area[i]=self.params_A[5]
            if self.analytical_area[i]<=0:
                self.analytical_area[i]=0.00000000001
           
        self.discretize()

        return self.analytical_area



    #IN: 4 2-element arrays corrseponding to A[x], time between letters
    #OUT:

    def get_path_to_next_state(self,x_next,A_next,n_next,t_between_st):
        steps=int(t_between_st*int(self.fs*self.intp_dec))
        #self.params_A[4]
        
        #print("sps",steps)

        for i in range(6):
            self.path_to_next_state_x[i]=np.linspace(self.params_x[i],x_next[i],steps)
            self.path_to_next_state_A[i]=np.linspace(self.params_A[i],A_next[i],steps)
            if i < 4:
                self.path_to_next_state_n[i]=np.linspace(self.params_n[i],n_next[i],steps)
                #print(self.path_to_next_state_n[i])

        #here potentially more avanced changes
        return steps
        #print(self.path_to_next_state)




        def map_model_to_leter(self,letter):

            pass



    #x_a is determined by other parameters, so when change detected it should be recalculated
        



