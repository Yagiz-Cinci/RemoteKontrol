from functools import wraps

class Tv():
    def __init__(self):
        self.Tv_status = True
        self.vol = 80
        
        

    @staticmethod    
    def check_Tv(func):
        @wraps(func)
        def wrapper(self,*args,**kwargs):
            if(not self.tv.Tv_status):
                print("Before The Start You Should Open Your TV")
                return
            return func(self,*args, **kwargs)
        return wrapper
    

tv = Tv()
        

