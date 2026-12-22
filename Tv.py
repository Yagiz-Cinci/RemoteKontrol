from functools import wraps

class Tv():

    name = "My TV"

    def __init__(self):
        self.Tv_status = False
        self.vol = 70
        self.channel_list  = ["TRT 1","Show TV","ATV","Kanal D"]
        self.fav_channels = []
        
        
    @staticmethod    
    def check_Tv(func):
        @wraps(func)
        def wrapper(self,*args,**kwargs):
            if(not self.tv.Tv_status):
                print("Before The Start You Should Open Your TV")
                return
            return func(self,*args, **kwargs)
        return wrapper

    @classmethod
    def change_tvName(cls,):
        a = input("Enter New Name: ")
        cls.name = a

    @property
    def show_tv_status(self):
        if(self.Tv_status):
            print("Tv is on")
            return "On"
        else:
            print("Tv is close")
            return "Close"

    def power_button(self):
        if(self.Tv_status == False):
            self.Tv_status = True
            print("Tv are opened")
            return self.Tv_status
        else:
            self.Tv_status = False
            print("Tv are Closed")
            return self.Tv_status

    def show_tvName(self):
        print(self.name)
            
        


tv = Tv()



 

