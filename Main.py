from Tv import Tv, tv
from RemoteKontrol import Remote_Kontrol
from ChannelManagement import Channel_Managment

"""

"""

tv = Tv()
rk = Remote_Kontrol(tv)
cd = Channel_Managment(tv)

#rk.manual_volume()
cd.random_channel_add()
cd.show_channel_list()
