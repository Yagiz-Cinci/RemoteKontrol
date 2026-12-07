class RemoteKontrol(): 
    #tüm volume methodları çalışıyor.
    def __init__(self):
       self.channel_index = 0
       self.vol = 50

    def volume_info(self):
        return f"Volume %{self.vol}"
    
    def volume_change(self):
        print("for quit press 'q'")
        while(True):
            a = input("Press 'u' for volume up and press 'l' for volume down: ")

            if((a == "q") or (a == "Q")):
                print("Volume: ", self.vol)
                break
            elif((a == "u" or (a == "U"))):
                if(self.vol == 100):
                    print("Volume Cannot Bigger Than % 100")
                else:
                    self.vol += 1
                    print("Volume Now: %",self.vol)
            elif((a == "l") or (a == "L")):
                if(self.vol == 0):
                    print("Volume Cannot Lower Than % 0")
                else:
                    self.vol -= 1
                    print("Volume Now: %",self.vol)
            else:
                print("...")
        return self.vol

    def mute_button(self):
        self.vol = 0
        return f"Tv muted, Volume: {self.vol}"

    def manual_volume(self):
        print("for quit enter 'q' volume now: ",self.vol)

        while(True):
            a = input("Please Enter volume: ")
            if(a == "q" or a == "Q"):
                print("quitted from manuel volume.")
                break
            else:
                try:
                    a = int(a)
                    if(a > 100):
                        print("volume cannot bigger than 100\n Volume: ",self.vol)
                    elif(a < 0):
                        print("volume cannot lower than 0\n Volume: ",self.vol)
                    else:
                        self.vol = a
                        print("Your volume now: ",self.vol)
                except ValueError:
                    print("Give a number")
        return self.vol
    
    def channel_change(self):
        pass       

kumanda = RemoteKontrol()
kumanda.manual_volume()
print(kumanda.volume_info())