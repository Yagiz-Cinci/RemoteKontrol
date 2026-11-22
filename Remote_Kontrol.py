from random import sample
from time import sleep

class RemoteKontrol():

    def __init__(self, channel_list = ["TRT 1","Show TV","ATV","Kanal D"], Tv_station = 0, vol = 50, channel_index = 0):
       self.channel_list = channel_list
       self.Tv_stiation = Tv_station
       self.vol = vol
       self.channel_index = channel_index

    def __str__(self):
        return f"Channels: {self.channel_list}"

    def __len__(self):
        return len(self.channel_list)

    def channel_count(self):
        return  f"Your TV has the following number of channels: {len(self.channel_list)}"

    
    def power_button(self):

        countdown = 3
        while(True):
            a = input("Press 'q' for Tv open also for close press 'w':  ")

            if((a == "q" or a == "Q") and self.Tv_station == 0):
                print("Tv Opened.")
                self.Tv_station = 1
            elif((a == "w" or a == "W") and self.Tv_station == 1):
                print("Tv Closed...")
                self.Tv_station = 0
            else:
                countdown -=1
                if(countdown == 0):
                    print("disconnect.")
                    break
                else:
                    print("...")

    def channel_add(self): # rastgele ekleme olayı eklenebilir ya ayrı bir fonksiyonla yada bu fonksiyon içerisinde args oluşturup verilen indexdeki elemanları eklemek mümkün olabilir idk

        channels = [
            # National General-Interest Broadcast Channels
            "Star TV", "NOW", "TV8", "Kanal 7", "Beyaz TV", "Teve2", "360", "a2",
            "TV8,5", "CNBC-e", "TLC", "DMAX", "Flash Haber TV", "TV4", "Vav TV",
            "Ekol TV", "TYT Türk", "Kanal B", "GZT", "Lâlegül TV",
            
            # News and economy channels
            "TRT Haber", "NTV", "CNN Türk", "Habertürk TV", "A Haber", "Haber Global",
            "Halk TV", "Sözcü TV (SZC)", "TELE1", "KRT TV", "TGRT Haber", "Ülke TV",
            "24 TV", "TV100", "Ulusal Kanal", "Bengü Türk TV", "Akit TV", "TV5",
            "Lider Haber TV", "Bloomberg HT", "A Para", "Ekotürk", "TH Türk Haber",
            "TGRT EU", "TRT World", "A News",
            
            # sports channels
            "TRT Spor", "TRT Spor Yıldız", "A Spor", "beIN Sports 1", "beIN Sports 2",
            "beIN Sports Haber", "S Sport", "S Sport 2", "Tivibu Spor", "Tivibu Spor 1",
            "Sports TV", "FB TV", "GS TV", "BJK TV", "Tay TV", "HT Spor",
            
            # kids and teenage channels
            "TRT Çocuk", "MinikaGO", "MinikaÇOCUK", "Cartoon Network", "Disney Junior",
            "BabyTV", "Spacetoon Türkiye", "TRT Genç", "Çocuk Smart",
            
            # Documentary, Culture, and Educational Channels
            "TRT Belgesel", "TRT 2", "TRT EBA", "TRT 4K", "Diyanet TV", "Yaban TV",
            "Tarih TV", "National Geographic", "Nat Geo Wild", "Discovery Channel",
            "BBC Earth", "Viasat History", "TGRT Belgesel",
            
            # Music Channels
            "TRT Müzik", "Kral Pop TV", "Dream Türk", "Number1 TV", "Number1 Türk TV",
            "Power TV", "PowerTürk TV", "TMB TV", "Milyon TV",
            
            # International
            "TBMM TV (TRT 3)", "TRT Türk", "TRT Avaz", "TRT Kurdî", "TRT Arabi",
            "ATV Avrupa", "Euro D", "EuroStar"
        ]        

        new_list = []
        print("Channels Searching...")
        sleep(3)
        for each in channels:
            new_list.append(each)
            if(each == "TRT Haber"):
                print(new_list,"\n")
                sleep(3)
            elif(each == "TRT Çocuk"):
                print(new_list,"\n")
                sleep(3)
            elif(each == "Dream Türk"):
                print(new_list,"\n")
                sleep(3)
            elif(each == "EuroStar"):
                print("Findend Channels;\n",new_list)

        #yada burada n seçilmesi durumunda verilen sayı kadar rastgele kanal eklenebilir yada manüel bir şekilde verilen kanal indexleri eklenebilir
        while(True):
            try:
                answer = input("\nDo you add all those channels? y/n : ")
                if(answer == "y" or answer == "Y"):
                    print("........")
                    sleep(4)
                    print("All channels uploaded!")
                    self.channel_list += new_list
                    break
                elif(answer == "n" or answer == "N"):
                    sleep(3)
                    a = input("You wanna ad some channels? y/n : ")
                    if((a == "n") or (a == "N")):
                        sleep(3)
                        print("Channel add process done...")
                        break
                    elif((a == "y") or (a == "Y")):
                        b = input("Press 1 for add random channel process or Press 2 for add channels by index: ")
                        if(b == "1"):
                            try:
                                c = int(input("Please enter number of channels do you want(Under 100): "))
                                print(".......")
                                sleep(3)
                                random_channel_list = sample(channels, c)
                                self.channel_list += random_channel_list
                                print("Random channel add process done.")
                                sleep(3)
                                print("Channel List; \n",self.channel_list)
                                break
                            except ValueError:
                                print("You can only enter Numbers!")

            except ValueError:
                print("Do you add all those channels? y/n")
                break

    def volume(self):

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
                        print("volume cannot bigger than 100\n volume: ",self.vol)
                    elif(a < 0):
                        print("volume cannot lower than 0\n Volume: ",self.vol)
                    else:
                        self.vol = a
                        print("Your volume now: ",self.vol)
                except ValueError:
                    print("Give a number")
                

    def channel_change(self):
        pass       
            

kumanda = RemoteKontrol()
kumanda.channel_add()


            
            
            


