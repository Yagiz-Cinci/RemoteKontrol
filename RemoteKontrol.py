from Tv import Tv, tv

class Remote_Kontrol(): 
    
    def __init__(self, unit):
        self.unit = unit
        self.channel_list = unit.channel_list
        self.tv = tv 
        self.vol = unit.vol
        self.previous_vol = self.vol

    @Tv.check_Tv
    def volume_info(self):
        return f"Volume %{self.vol}"

    @Tv.check_Tv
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

    @Tv.check_Tv
    def mute_button(self):

        if(self.vol != 0):
            self.vol = 0
            print("Tv muted. '%{}'".format(self.vol))
            return self.vol
        elif(self.vol == 0):
            self.vol += self.previous_vol
            print("Mute unlock '%{}'".format(self.vol))
            return self.vol
            

    @Tv.check_Tv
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

    @Tv.check_Tv
    def channel_change(self):

        print("Press 'u' to go to the next channel, and l to return to the previous channel.")
        index = 0

        while(True):

            prompt = input("Press q for quit: ")
            
            if(prompt == "q" or prompt == "Q"):
                print(f"Done, Channel now: {self.channel_list[index]}")
                break
            else:
                if(prompt == "u" or prompt == "U"):
                    if(index < len(self.channel_list) -1):
                        index += 1
                        print(f"Channel index: {index} Channel: {self.channel_list[index]}")
                    else:
                        index = 0
                        print(f"Channel index: {index} Channel: {self.channel_list[index]}")
                elif(prompt == "l" or prompt == "L"):
                    if(index > 0):
                        index -= 1
                        print((f"Channel index: {index} Channel: {self.channel_list[index]}"))
                    else:
                        index = len(self.channel_list) -1
                        print((f"Channel index: {index} Channel: {self.channel_list[index]}"))
                else:
                    print("...")

    @Tv.check_Tv
    def channel_enter(self):
        
        while(True):
            try:
                index = int(input("Enter a channel index: "))

                if(index < len(self.channel_list)):
                    print(f"Channel: {self.channel_list[index]}")
                    return self.channel_list[index]
                else:
                    print("Entry is out of channel list range")
            except (ValueError):
                print("Try numbers")

       

