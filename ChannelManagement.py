from random import sample
from time import sleep
from Tv import Tv,tv

class Channel_Managment():

    def __init__(self,unit):
        self.unit = unit
        self.tv = tv
        self.channel_list = unit.channel_list
        self.fav_channels = unit.fav_channels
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

    @Tv.check_Tv
    def __len__(self):
        return len(self.channel_list)

    @Tv.check_Tv
    def channel_count(self):
        return  f"Your TV has the following number of channels: {len(self.channel_list)}"

    @Tv.check_Tv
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


    @Tv.check_Tv
    def random_channel_add(self):
        new_list = []
        try:
            prompt = int(input(f"How many channels would you like to add? (You can only choose under {len(self.channels)}): "))

            if((prompt < len(self.channels)) and (prompt > 0)):
                print(".....")
                sleep(2)
                print("The process is complete.")
                new_list.append(sample(self.channels, prompt))
                for channel in new_list:
                    self.channel_list += channel
                return self.channel_list
            else:
                print("You Should Enter number Between(1,102)")
            
        except ValueError:
            print("Only Numbers!")

    @Tv.check_Tv
    def show_channel_list(self):
        for index, channel in enumerate(self.channel_list):
            print(f"index: {index} Channel: {channel}")

    @Tv.check_Tv
    def remove_channel(self):
        self.show_channel_list()

        
        while(True):
            try:
                prompt = int(input("\nPress 0 for index-based deletion and 1 for deletion based on channel name: "))
                match (prompt):
                    case 0:
                        prompt2 = int(input("Give That Channel's index: "))
                        print(f"Channel was deleted... ({self.channel_list.pop(prompt2)})")
                        return self.channel_list
                    case 1:
                        prompt3 = input("Channel Name: ")
                        print(f"Channel was deleted... ({prompt3})")
                        self.channel_list.remove(prompt3)
                        return self.channel_list
                    case _:
                        print("...")
            except (ValueError,IndexError):
                    print("Out of list range! or wrong value!")


    @Tv.check_Tv
    def add_fav(self):
        self.show_channel_list()

        while(True):

            try:
                prompt = int(input("\nPress 0 for index-based fav channel addition and 1 for name-based: "))

                match prompt:
                    case 0:
                        prompt2 = int(input("Give a channel index: "))
                        self.fav_channels.append(self.channel_list[prompt2])
                        print(f"Channel added To favorite channel list ({self.channel_list[prompt2]})")
                        return self.fav_channels
                    case 1:
                        prompt3 = input("Enter channel name: ")
                        self.fav_channels.append(self.channel_list.index(prompt3))
                        print(f"Channel added To favorite channel list ({prompt3})")
                        return self.fav_channels
                    case _:
                        print("...")

            except (ValueError, IndexError):
                print("Out of range or wrong value!")

    @Tv.check_Tv
    def show_fav_list(self):
        print(f"Favorite channel List: {self.fav_channels}")