from Tv import Tv
from RemoteKontrol import Remote_Kontrol
from ChannelManagement import Channel_Managment

"""
Bu projenin amacı şahsımca Nesne Yönelimli Programlama konusunda biraz daha derinleşebilmek,
deneyim sahibi olmak ve programlama becerilerimi geliştirmeyi amaçlamaktadır.

The purpose of this project is to deepen my understanding of Object-Oriented Programming (OOP),
gain practical experience, and further improve my programming skills

"""

tv = Tv()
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