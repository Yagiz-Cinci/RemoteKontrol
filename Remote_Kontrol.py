from random import sample
from time import sleep

class RemoteKontrol(): #channel managment classı tasarlanacak, channel index kumandada kalıcak channel list managmenta aktarılcak bir kaç yeni özellik ekleyeceğiz, ayrıca 
    # bu classa favori kanallar olsun kanal silme olsun bunun gibi özellikler ekleyeceğiz, ve bunu tv station durumunu kontrol ederek gerçekleştireceğiz.
    # cm classına mevcut kanal listesinden bir kanalın varlığı sorgulanmak istensin ve bu sorgu işlemini staticmethod tagi ile yapalım.
    #belki bir decorator class oluşturulabilir remotekontrol classı için bu sayede bir çok işlemimizde tv_station durumu kontrol edilip ona göre işlem gerçekleştirilebilir.
    def __init__(self, channel_list = ["TRT 1","Show TV","ATV","Kanal D"], Tv_station = 0, vol = 50, channel_index = 0):
       self.channel_list = channel_list
       self.Tv_stiation = Tv_station
       self.vol = vol
       self.channel_index = channel_index

    def __str__(self):
        return f"Channels: {self.channel_list}"

    def __len__(self):
        return len(self.channel_list)

    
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
                
    #kanal değiştirme fonksiyonu eklensin
    def channel_change(self):
        pass       
            
class ChannelManagment(RemoteKontrol):

    def __init__(self, channel_list  = ["TRT 1","Show TV","ATV","Kanal D"], Tv_station = 0, channel_index = 0):
        super().__init__(channel_list, Tv_station, channel_index)
        self.fav = []
        self.channels = [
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


    def channel_count(self):
        return  f"Your TV has the following number of channels: {len(self.channel_list)}"

    #ve manüel yazarak elle kanal ekleme gerçekleşsin
    #kanal silme fonksiyonu getirilsin
    #kanal favorileme ve favorilenen kanalların bulunduğu bir liste eklensin
    def channel_search(self):

        new_list = []
        print("Channels Searching...")
        sleep(3)

        for each in self.channels:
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

        print(f"\nChannel Count: {len(self.channels)}")
        while(True):       
            answer = input("\nDo you add all those channels? y/n : ")
            if(answer == "y" or answer == "Y"):
                print("........")
                sleep(4)
                print("All channels uploaded!")
                self.channel_list += new_list
                break
            elif(answer == "n" or answer == "N"):
                print("Channel add process done...")
                print("Channel List: ",self.channel_list)
                break
        return self.channel_list

    
    def random_channel_add(self):
        new_list = []
        try:
            prompt = int(input(f"How many channels would you like to add? (You can only choose under {len(self.channels)}): "))

            if(prompt < len(self.channels)):
                print(".....")
                sleep(2)
                new_list.append(sample(self.channels, prompt))
                for channel in new_list:
                    self.channel_list += channel
                return self.channel_list
            else:
                print("You Should Enter Under 102")
            
        except ValueError:
            print("Only Numbers!")

    def show_channel_list(self):
        for index, channel in enumerate(self.channel_list):
            print(f"index: {index} Channel: {channel}")
               



searcher = ChannelManagment()                     
kumanda = RemoteKontrol()
print(searcher.random_channel_add())
searcher.show_channel_list()


            
            
            


