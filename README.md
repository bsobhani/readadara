To install, go to the same directory as this README file, and run:

```
pip install -r requirements.txt
pip install .
```

See examples/ folder for examples

# Basic Usage

## Reading files

Files can be read with "AdaraFileReader" class. Here is an example usage:

```
filename = "/SNSlocal/sms/data/20240804/20240804-024737.514594566-run-252079/m00000001-f00000001-run-252079.adara"
reader = AdaraFileReader(filename)
for packet in reader.read_generator():
	print(packet)

```

this will output something like:

```
...
<readadara.adara_reader.AdaraRTDLPacket object at 0x7fe085f626e0>
<readadara.adara_reader.AdaraBeamMonitorEventPacket object at 0x7fe085f61e70>
<readadara.adara_reader.AdaraBankedEventPacketLazy object at 0x7fe085f61db0>
<readadara.adara_reader.AdaraRTDLPacket object at 0x7fe085f60eb0>
<readadara.adara_reader.AdaraBeamMonitorEventPacket object at 0x7fe085f61d20>
<readadara.adara_reader.AdaraBankedEventPacketLazy object at 0x7fe085f626e0>
<readadara.adara_reader.AdaraIntPacket object at 0x7fe085f61e70>
<readadara.adara_reader.AdaraIntPacket object at 0x7fe085f61db0>
<readadara.adara_reader.AdaraDoublePacket object at 0x7fe085f60eb0>
<readadara.adara_reader.AdaraDoublePacket object at 0x7fe085f61d20>
<readadara.adara_reader.AdaraDoublePacket object at 0x7fe085f626e0>
<readadara.adara_reader.AdaraDoublePacket object at 0x7fe085f61e70>
<readadara.adara_reader.AdaraRTDLPacket object at 0x7fe085f61db0>
...
```

The are the packets in the file. 

## Parsing packets

There are several ways of extracting the data from the packets printed in the previous example. The most straightforward way is with the ".to_dict()" method, which every packet type has. If the above code is modified to do "print(packet.to_dict())" instead of "print(packet)", the output contains the following:

```
...
{'format_int': 8389120, 'timestamp_s': 1091587689, 'timestamp_ns': 156062215, 'payload_length': 20, 'device_id': 5, 'variable_id': 1, 'severity': 0, 'status': 0, 'value': 0.848941112774739}
{'format_int': 8389120, 'timestamp_s': 1091587689, 'timestamp_ns': 172712730, 'payload_length': 20, 'device_id': 5, 'variable_id': 1, 'severity': 0, 'status': 0, 'value': 0.8488753991787665}
{'format_int': 256, 'timestamp_s': 1091587678, 'timestamp_ns': 483003667, 'charge': 10885520, 'payload_length': 120, 'flavor': 1, 'cycle': 417, 'veto_flags': 4, 'tstat': 15, 'bcy': 0, 'bvt': 0, 'intra_pulse_time': 0, 'tof_offset': 0, 'ring_period': 911160, 'frames': [{'frame_data': 4264014, 'fna': 1}, {'frame_data': 1249118, 'fna': 2}, {'frame_data': 1886733, 'fna': 3}, {'frame_data': 14371108, 'fna': 5}, {'frame_data': 0, 'fna': 6}, {'frame_data': 984, 'fna': 7}, {'frame_data': 0, 'fna': 15}, {'frame_data': 1, 'fna': 17}, {'frame_data': 4, 'fna': 24}, {'frame_data': 417, 'fna': 25}, {'frame_data': 60, 'fna': 26}, {'frame_data': 659458, 'fna': 28}, {'frame_data': 98, 'fna': 29}, {'frame_data': 82804, 'fna': 30}, {'frame_data': 75090, 'fna': 31}, {'frame_data': 90, 'fna': 32}, {'frame_data': 0, 'fna': 33}, {'frame_data': 0, 'fna': 34}, {'frame_data': 1088125, 'fna': 35}, {'frame_data': 3905, 'fna': 36}, {'frame_data': 258126, 'fna': 37}, {'frame_data': 110592, 'fna': 38}, {'frame_data': 65534, 'fna': 40}, {'frame_data': 2, 'fna': 41}, {'frame_data': 0, 'fna': 42}], 'cor': 0}
{'format_int': 4194561, 'timestamp_s': 1091587678, 'timestamp_ns': 483003667, 'charge': 0, 'payload_length': 16, 'energy': 1299981151, 'cycle': 417, 'flags': 2, 'veto_flags': 4, 'beam_monitor_sections': []}
{'format_int': 4194305, 'timestamp_s': 1091587678, 'timestamp_ns': 483003667, 'charge': 0, 'payload_length': 16, 'energy': 1299981151, 'cycle': 417, 'flags': 2, 'veto_flags': 4, 'source_sections': []}
...
```

The ".to_dict()" method extracts all data from the packet at once. For performance and memory reasons, it is not always desirable to do this, so there are other methods to allow the user to more selectively extract data. These will be described at a later date.

## Live stream

The live stream can be read in the same way as files. Simply use the AdaraLiveStreamReader, specifying the hostname and port the constructor. Here is a simple example:

```
hostname = 'bl10-daq1'
port = 31415
reader = AdaraLiveStreamReader(hostname, port)
g = reader.read_generator()
for packet in g:
	print(packet)
```
