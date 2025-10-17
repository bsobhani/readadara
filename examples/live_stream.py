#import readadara.adara_reader
from readadara import AdaraLiveStreamReader
import time

reader = AdaraLiveStreamReader('10.111.30.150', 31415)
g = reader.read_generator()
while True:
	packet = next(g)
	print(packet)
	packet_type_name = type(packet).__name__
	if packet_type_name == "AdaraBankedEventPacket" or packet_type_name == "AdaraEventPacket":
		print(packet.get_events())
	time.sleep(.01)
