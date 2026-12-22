from Tv import tv
from RemoteKontrol import Remote_Kontrol
from ChannelManagement import Channel_Managment
from time import sleep

"""
Bu projenin amacı şahsımca Nesne Yönelimli Programlama konusunda biraz daha derinleşebilmek,
deneyim sahibi olmak ve programlama becerilerimi geliştirmeyi amaçlamaktadır.

The purpose of this project is to deepen my understanding of Object-Oriented Programming (OOP),
gain practical experience, and further improve my programming skills

"""


rk = Remote_Kontrol(tv)
cd = Channel_Managment(tv)

"test"

#print(len(cd))
#print(cd.channel_count())
#cd.channel_search()
#cd.random_channel_add()
#cd.show_channel_list()

#print(rk.volume_info())
#rk.volume_change()
#print(rk.mute_button())
#rk.manual_volume()
#rk.channel_change()
#rk.channel_enter()
#cd.remove_channel()
#cd.add_fav()
#cd.show_fav_list()

#tv.power_button()
#rk.mute_button()
#cd.show_channel_list()
#rk.mute_button()

def tv_manegement():

    commands = {
        "a": tv.power_button,
        "b": tv.show_tvName,
        "c": tv.change_tvName,
        "d": cd.channel_count,
        "e": cd.show_channel_list,
        "f": cd.show_fav_list,
        "g": cd.channel_search,
        "h": cd.random_channel_add,
        "i": cd.add_fav,
        "j": cd.remove_channel,
        "k": rk.volume_info,
        "l": rk.mute_button,
        "m": rk.volume_change,
        "n": rk.manual_volume,
        "o": rk.channel_change,
        "p": rk.channel_enter
    }

    print("""
            Welcome to tv manegement system.
            
            
            1) Tv Process;
                a) Open Button
                b) Show Tv Name
                c) Change Tv Name

            2) Channel Manegement;
                d) Show Channel Count
                e) Show Channel List
                f) Show Fav Channel List
                g) Channel Search
                h) Random Channel Add
                i) Add to Favorite List
                j) Remove Channel
                        
            3) Remote Kontrol Process;
                k) Show Volume %
                l) Mute Button
                m) Volume Change
                n) Manuel Volume Change
                o) Channel Change
                p) Manuel Channel Change

            For quit press 'q' ...
                """)
    
    while(True):

        choice = input("Enter a process: ")
        command = commands.get(choice)


        if(choice == "q"):
            print("Tv Manegment Process Done Goodbye...")
            break
        elif(command):
            command()
        else:
            print("...")
            
    

tv_manegement()
