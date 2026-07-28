from readadara import AdaraLiveStreamReader
import time

reader = AdaraLiveStreamReader('localhost', 31428)
g = reader.read_generator()
i = 0
for packet in g:
	print("received", packet, i)
	i += 1
print("Finished")
