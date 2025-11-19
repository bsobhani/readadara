from readadara import AdaraLiveStreamReader, AdaraRunReader
import time

#reader = AdaraLiveStreamReader('10.111.30.150', 31415)
#reader = AdaraLiveStreamReader('bl10-daq1', 31415)
reader = AdaraRunReader(14749)
g = reader.read_generator()
for packet in g:
	#print(packet)
	packet_type_name = type(packet).__name__
	if packet_type_name == "AdaraBankedEventPacket" or packet_type_name == "AdaraEventPacket":
		print(packet.get_events())
	#time.sleep(.01)
