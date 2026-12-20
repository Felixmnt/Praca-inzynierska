import numpy as np
import area_stuff as ar

air_dens=0.001204#g/cm3
sound_speed=35300#cm/s


class Tract:


    def __init__(self,tr_len,sec_num):
       
        self.sections_num=sec_num#contrallable by user, only overwritten by set_letter
        self.curr_area_func=np.zeros(self.sections_num,dtype=float)#area function which is currently used in sim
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

        #analytical function to be discretized, output of calc_tract
        self.analytical_area=np.arange(0,self.tract_len,0.01,dtype=float)
        
        
        # === incjalizacje funkcji przekroju ===

        #initalize hardcoded parameters
        self.analytical_area[0:self.params_x[0]*100]=self.params_A[0]
        self.analytical_area[int(self.params_x[4]*100):int(self.params_x[5]*100)]=self.params_A[5]
       



        #====== movement/interpolation parameters========
        self.intp_dec=1/100 #update freq *-1
        self.arr: np.ndarray = np.empty(0, dtype=np.float64)
        self.path_to_next_state_A=np.empty(6,dtype=object)
        self.path_to_next_state_x=np.empty(6,dtype=object)
        self.path_to_next_state_n=np.empty(4,dtype=object)




    def get_fs(self):
        self.fs=(sound_speed*self.sections_num)/(2*self.tract_len)

    def reset(self):
        
        self.calc_tract()

        #self.get_fs()


    #based on current track len, and amount of sections maps positions of control paramters to according sections
    #IN: semi-analytical areafunction
    #OUT: discretized to num of sections 
    def discretize(self):
        len_of_sec=int(self.analytical_area.shape[0]/self.sections_num )         
        for i in range(0,self.sections_num-1):
            self.curr_area_func[i]=np.mean(self.analytical_area[i*len_of_sec:(i+1)*len_of_sec])
        self.curr_area_func[-1]=self.analytical_area[-1]
    
    
    step=0.1
    def calc_tract(self):

        self.analytical_area=np.arange(0,self.tract_len,self.step)#in cm e-3 precision
        #could cut out first and last section

        self.get_fs()
        
        eps=1e-13

        for i in range(self.analytical_area.shape[0]):
            icm=i*self.step#i in cm

            if(icm<self.params_x[0]):
                self.analytical_area[i]=self.params_A[0]

            if(self.params_x[0]<=icm<self.params_x[1]):
                self.analytical_area[i]=((self.params_A[1]+self.params_A[0])/2)+((self.params_A[1]-self.params_A[0])/2)*np.cos(np.pi*((self.params_x[1]-icm)/(self.params_x[1]-self.params_x[0]+eps)+eps)**self.params_n[0])    
            
            if(self.params_x[1]<=icm<=self.params_x[2]):
                self.analytical_area[i]=((self.params_A[2]+self.params_A[1])/2)+((self.params_A[2]-self.params_A[1])/2)*np.cos(np.pi*((self.params_x[2]-icm)/(self.params_x[2]-self.params_x[1]+eps)+eps)**self.params_n[1])

            if(self.params_x[2]<=icm<=self.params_x[3]):
                self.analytical_area[i]=((self.params_A[3]+self.params_A[2])/2)+((self.params_A[3]-self.params_A[2])/2)*np.cos(np.pi*((self.params_x[3]-icm)/(self.params_x[3]-self.params_x[2]+eps)+eps)**self.params_n[2])

            if(self.params_x[3]<=icm<=self.params_x[4]):
                self.analytical_area[i]=((self.params_A[4]+self.params_A[3])/2)+((self.params_A[4]-self.params_A[3])/2)*np.cos(np.pi*((self.params_x[4]-icm)/(self.params_x[4]-self.params_x[3]+eps)+eps)**self.params_n[3])

            if(icm>self.params_x[4]):
                self.analytical_area[i]=self.params_A[5]

            if self.analytical_area[i]<=0:
                self.analytical_area[i]=eps           
        self.discretize()

        return self.analytical_area


   # def calculate_path():

    
    
    #IN: 4 2-element arrays corrseponding to A[x],x,n and time between letters
    #OUT: nonlinear pat to next point using cosine interpolation 
    def cosine_intep(self,x_next,A_next,n_next,t_between_st):
        steps=int(t_between_st*int(self.fs*self.intp_dec))
       
        x_sync= lambda x,x_p,x_n:((x-x_n)/(x_p-x_n))  

        for i in range(6):

            scale_A=(A_next[i]-self.params_A[i])
            move_A= (A_next[i]-self.params_A[i])/2+self.params_A[i]

            #aviod invalid values
            if(scale_A==0 or (self.params_x[i]-x_next[i])==0):
                self.path_to_next_state_x[i]=np.linspace(self.params_x[i],x_next[i],steps)
                self.path_to_next_state_A[i]=np.linspace(self.params_A[i],A_next[i],steps)
            else:
                self.path_to_next_state_x[i]=np.linspace(self.params_x[i],x_next[i],steps)
                self.path_to_next_state_A[i]=(np.cos(x_sync(self.path_to_next_state_x[i],self.params_x[i],x_next[i])*np.pi)/2)*scale_A+move_A
            if i < 4:
                self.path_to_next_state_n[i]=np.linspace(self.params_n[i],n_next[i],steps)

    #crazy stuff
    def path_for_r(self,x_next,A_next,n_next,t_between_st):
        
        steps=int(t_between_st*int(self.fs*self.intp_dec))
        #duration of one tounge move in secs 
        swing_dur=0.05
        swing_dur_fs=int(swing_dur*int(self.fs*self.intp_dec))
        swing_times=int(steps/swing_dur_fs)
        self.path_to_next_state_x[4]=np.zeros(steps)
        self.path_to_next_state_A[4]=np.zeros(steps)
        print(len(self.path_to_next_state_x[4]))

        print(swing_times)

        for i in range(swing_times-1):

            if((i/2)==0):
                self.path_to_next_state_x[3][i*swing_dur_fs:(i+1)*swing_dur_fs]=np.linspace(self.params_x[3],x_next[3],swing_dur_fs)
                self.path_to_next_state_A[3][i*swing_dur_fs:(i+1)*swing_dur_fs]=np.linspace(self.params_A[3],A_next[3],swing_dur_fs)
          
                self.path_to_next_state_x[4][i*swing_dur_fs:(i+1)*swing_dur_fs]=np.linspace(self.params_x[4],x_next[4],swing_dur_fs)
                self.path_to_next_state_A[4][i*swing_dur_fs:(i+1)*swing_dur_fs]=np.linspace(self.params_A[4],A_next[4],swing_dur_fs)
            else:
               #print("=======")
               #print(i)
               #print("hap",np.shape(self.path_to_next_state_x[4][i*swing_dur_fs:(i+1)*swing_dur_fs]))
               #print("sad",np.shape(np.linspace(self.params_x[4],x_next[4],swing_dur_fs)))
               #print("params_x[4]:", np.shape(self.params_x[4]))
               #print("Target:", self.path_to_next_state_x[4].shape)
               #print("x_next[4]:", np.shape(x_next[4]))
               #print(swing_dur_fs)

                self.path_to_next_state_x[3][i*swing_dur_fs:(i+1)*swing_dur_fs]=np.linspace(x_next[3],self.params_x[3],swing_dur_fs)
                self.path_to_next_state_A[3][i*swing_dur_fs:(i+1)*swing_dur_fs]=np.linspace(A_next[3],self.params_A[3],swing_dur_fs)

                self.path_to_next_state_x[4][i*swing_dur_fs:(i+1)*swing_dur_fs]=np.linspace(x_next[4],self.params_x[4],swing_dur_fs)
                self.path_to_next_state_A[4][i*swing_dur_fs:(i+1)*swing_dur_fs]=np.linspace(A_next[4],self.params_A[4],swing_dur_fs)


    #IN: 4 2-element arrays corrseponding to A[x],x,n and time between letters
    #OUT: 
    def get_path_to_next_state(self,x_next,A_next,n_next,t_between_st):
        steps=int(t_between_st*int(self.fs*self.intp_dec))
        
        for i in range(6):
            self.path_to_next_state_x[i]=np.linspace(self.params_x[i],x_next[i],steps)
            self.path_to_next_state_A[i]=np.linspace(self.params_A[i],A_next[i],steps)
            if i < 4:
                self.path_to_next_state_n[i]=np.linspace(self.params_n[i],n_next[i],steps)

        return steps




        def map_model_to_leter(self,letter):

            pass



        



