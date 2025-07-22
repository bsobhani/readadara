import os
import numpy as np
import struct
import time
class AdaraTextReader:
	def get_filename(self):
		#return "/SNSlocal/sms/data/20250220/20250220-165151.484810626/m00000001-f00000001.adara"
		return "/SNSlocal/sms/data/20250220/20250220-165151.484810626/ds00000001-s00000001.adara"
		#return "m00000001-f00000001.adara"
		#return "m00000003-f00000001-run-5134.adara"
		#return "ds00000001-s00000001-run-5134.adara"
		#return "ds00000001-s00000001-run-5146.adara"
	def read(self):
		#cmd = "cat {} | adara-parser --events".format(self.get_filename())
		#cmd = "cat {} | /home/controls/config-daq1/deploy/adara-parser --events".format(self.get_filename())
		cmd = "cat {} | /home/controls/config-daq1/deploy/adara-parser --events | iconv -c -f utf-8 -t utf-8".format(self.get_filename())
		return os.popen(cmd).read()
	def get_parsed_events(self):
		text = self.read()
		lines = text.split("\n")
		events = []
		for line in lines:
			if "seconds" in line and "cycle" not in line:
				spl = line.split()
				t_str = spl[1]
				p_str = spl[2]
				tof = int(t_str, 16)
				pixid = int(p_str, 16)
				events.append((pixid, tof))
		return np.array(events)
		#return events
	def read_events_into_queue(self):
		self.event_queue = self.get_parsed_events()
	def pop_n_events(self, n):
		r = self.event_queue[:n]
		self.event_queue = self.event_queue[n:]
		return r

def packet_bytes_to_format_int(packet_bytes):
	return int.from_bytes(packet_bytes[4:8], "little")

class AdaraRawPacket:
	def get_payload_length(self):
		return int.from_bytes(self.packet_b[:4], "little")
	def get_format_int(self):
		return int.from_bytes(self.packet_b[4:8], "little")
	def get_timestamp_s(self):
		return int.from_bytes(self.packet_b[8:12], "little")
	def get_timestamp_ns(self):
		return int.from_bytes(self.packet_b[12:16], "little")
	def get_timestamp(self):
		return self.get_timestamp_s() + self.get_timestamp_ns()*10**(-9)
	def get_length(self):
		return len(self.packet_b)
	def get_events_b(self):
		return self.packet_b[16+24:]
	def get_charge_b(self):
		return self.packet_b[16+8:16+11]
	def get_charge(self):
		row = int.from_bytes(self.get_charge_b(), "little")
		#pc_10 = row & (2**24-1)
		pc_10 = row
		return pc_10*10
		
	def get_events(self):
		if self.events_preloaded is not None:
			return self.events_preloaded
		return self.get_events_()
	def get_events_(self):
		events_b = self.get_events_b()
		num_events = len(events_b)//8
		L = struct.unpack("<"+"ii"*num_events, events_b)
		L = [(L[i], L[i+1]) for i in range(len(L)//2)]
		return L
		tofs = [L[i*2] for i in range(num_events)]
		pixids = [L[i*2+1] for i in range(num_events)]
		#return L
		#return [np.array(tofs), np.array(pixids)]
		return [tofs, pixids]
		
	def __init__(self, packet_b):
		self.packet_b = packet_b
		self.events_preloaded = None

class AdaraEventPacket(AdaraRawPacket):
	pass

def parse_bank_section(b):
	bank_id = int.from_bytes(b[:4], "little")
	event_count = int.from_bytes(b[4:8], "little")
	#print(b)
	print(event_count)
	print(len(b[:2*4*event_count]))
	L = struct.unpack("<"+"ii"*event_count, b[8:8+2*4*event_count])
	L = [(L[i], L[i+1]) for i in range(len(L)//2)]
	#print(L)
	r = {}
	r["bank_id"] = bank_id
	r["event_count"] = event_count
	r["banked_events"] = L
	return r
	
def parse_source_section(b):
	source_id = int.from_bytes(b[:4], "little")
	intra_pulse_time = int.from_bytes(b[4:8], "little")
	tof_offset = int.from_bytes(b[8:12], "little")
	bank_count = int.from_bytes(b[12:16], "little")
	bank_sections = []
	pointer = 0
	for i in range(bank_count):
		#bank_section_b = b[16+i*4:16+i*4+4]
		bank_section_b = b[pointer+16:]
		bank_section = parse_bank_section(bank_section_b)
		bank_sections.append(bank_section)
		bss = calc_bank_section_size(bank_section)
		#print("bank section size", bss)
		pointer += bss
	r = {}
	r["source_id"] = source_id
	r["intra_pulse_time"] = intra_pulse_time
	r["tof_offset"] = tof_offset
	r["bank_count"] = bank_count
	r["bank_sections"] = bank_sections
	return r
	
def calc_bank_section_size(bank_section):
	return 8 + bank_section["event_count"]*8

def calc_source_section_size(source_section):
	bank_sections_size = sum([calc_bank_section_size(bank_section) for bank_section in source_section["bank_sections"]])
	return bank_sections_size + 16
	
class AdaraBankedEventPacket(AdaraRawPacket):
	def get_source_sections_b(self):
		return self.packet_b[16+16:]
	def get_source_sections(self):
		pointer = 0
		source_sections = []
		while pointer < len(self.get_source_sections_b()):
			source_section = parse_source_section(self.get_source_sections_b()[pointer:])
			source_sections.append(source_section)
			source_section_size = calc_source_section_size(source_section)
			pointer += source_section_size
		return source_sections

	def get_events_(self):
		source_sections = self.get_source_sections()
		events = []
		for source_section in source_sections:
			bank_sections = source_section["bank_sections"]
			for bank_section in bank_sections:
				events += bank_section["banked_events"]

		return events
		
	
class AdaraRTDLPacket(AdaraRawPacket):
	def get_charge_b(self):
		return self.packet_b[16:16+3]

class AdaraNullPacket(AdaraRawPacket):
	def get_events(self):
		return []

class AdaraDoublePacket(AdaraRawPacket):
	def get_device_id(self):
		return int.from_bytes(self.packet_b[16:20], "little")
	def get_variable_id(self):
		return int.from_bytes(self.packet_b[20:24], "little")
	def get_severity(self):
		return int.from_bytes(self.packet_b[24:26], "little")
	def get_status(self):
		return int.from_bytes(self.packet_b[26:28], "little")
	def get_value(self):
		return struct.unpack("<d", self.packet_b[28:36])

class AdaraFileReader:
	def __init__(self, filename=None):
		self.set_filename(filename)
	def get_filename(self):
		#return "/SNSlocal/sms/data/20250220/20250220-165151.484810626/m00000001-f00000001.adara"
		#return "m00000001-f00000001.adara"
		#return "m00000003-f00000001-run-5134.adara"
		#return "ds00000001-s00000001-run-5134.adara"
		#return "ds00000001-s00000001-run-5146.adara"
		return self.filename
		#return "/SNSlocal/sms/data/20250220/20250220-165151.484810626/ds00000001-s00000001.adara"
		#return "/SNSlocal/sms/data/20250410/20250410-165440.293018212-run-257038/ds00000001-s00000017-run-257038.adara"
	def set_filename(self, filename):
		self.filename = filename
	def read(self):
		f = open(self.get_filename(), "rb")
		self.packets = read_all_packets(f)
	def read_generator(self):
		f = open(self.get_filename(), "rb")
		return read_packets_generator(f)
		

	def preload_events(self):
		all_events_b_L = []
		event_packets = [p for p in self.packets if p.get_format_int()==768]
		all_events_b_L = [p.get_events_b() for p in event_packets]
		event_lengths = [len(e)//(2*4) for e in all_events_b_L]
		all_events_b = b''.join(all_events_b_L)
		print(sum(event_lengths), len(all_events_b)//8, len(all_events_b),len(all_events_b)%8, len(event_packets))
		num_events = sum(event_lengths)
		num_packets = len(event_packets)
		all_events_flat = struct.unpack("<"+"ii"*num_events, all_events_b)
		all_events = [(all_events_flat[i], all_events_flat[i+1]) for i in range(len(all_events_flat)//2)]
		print("start for loop")
		#cum_sum = [sum(event_lengths[:i]) for i in range(len(event_lengths))]
		cum_sum = np.cumsum(event_lengths)
		print("after cumsum")
		"""
		for i in range(len(event_lengths)):
			start = cum_sum[i]
			size = event_lengths[i]
			event_packets[i].events_preloaded = all_events[start:start+size]
		"""
		chunked_events = np.split(all_events, cum_sum)
		chunked_events = [list(ch) for ch in chunked_events]
		print("after split")
		for i in range(len(event_lengths)):
			event_packets[i].events_preloaded = chunked_events[i]

		print("end for loop")

	
	def get_all_events(self):
		all_events_b_L = []
		event_lengths = []
		timestamps = []
		count = 0
		for p in self.packets:
			count += 1
			#event_lengths.append(len(p.get_events_b()))
			#all_events_b += p.get_events_b()
			if p.get_format_int()!=768:
				continue
			timestamps.append(p.get_timestamp())
			all_events_b_L.append(p.get_events_b())
		all_events_b = b''.join(all_events_b_L)
		num_events = len(all_events_b)//8
		print(len(all_events_b), len(all_events_b)%8)
		L = struct.unpack("<"+"ii"*num_events, all_events_b)

class AdaraMultiFileReader:
	def __init__(self, filename_list=[]):
		self.set_filename_list(filename_list)
	def set_filename_list(self, filename_list):
		self.filename_list = filename_list
	def read_generator(self):
		for fn in self.filename_list:
			reader = AdaraFileReader(fn)
			g = reader.read_generator()
			for packet in g:
				yield packet

def get_all_files(base_path):
	try:
		walk = os.walk(base_path)
	except:
		walk = os.walk("./")
	paths = []
	for e in walk:
		for f in e[2]:
			if "ds" not in f and "m000" not in f:
				continue
			if "adara" not in f:
				continue
			full_path = e[0]+"/"+f
			paths.append(full_path)
	return paths


class AdaraRunReader:
	def __init__(self, run_number):
		self.run_number = int(run_number)
	def get_all_files(self):
		base_path = "/SNSlocal/sms/data/"
		#return list(os.walk(base_path))
		return get_all_files(base_path)
	def get_run_files(self):
		#paths = list(os.walk(str(self.run_number)))
		paths = self.get_all_files()
		paths = [p for p in paths if str(self.run_number) in p]
		print(paths)
		paths = [p for p in paths if "ds00000001" in p]
		paths = sorted(paths)
		print("the paths are", paths)
		return paths
	def read_generator(self):
		return AdaraMultiFileReader(self.get_run_files()).read_generator()

def read_packet(f):
	p = f.tell()
	payload_length_b = f.read(4)
	payload_length = int.from_bytes(payload_length_b, "little")
	f.seek(p)
	packet_b = f.read(payload_length + 16)
	if not packet_b:
		return None
	format_int = packet_bytes_to_format_int(packet_b)
	if format_int == 768:
		return AdaraEventPacket(packet_b)
	if format_int == 256:
		return AdaraRTDLPacket(packet_b)
	if format_int == 0:
		return AdaraRawPacket(packet_b)
	if format_int == 4194305:
		return AdaraBankedEventPacket(packet_b)
	if format_int == 8389120:
		return AdaraDoublePacket(packet_b)
		
	return AdaraNullPacket(packet_b)
	#return AdaraPacket(packet_b)

"""
def read_all_packets(f):
	L = []
	total_size = 0
	while True:
		packet = read_packet(f)
		if packet is None:
			return L
		L.append(packet)
"""
def read_packets_generator(f):
	p = read_packet(f)
	while p is not None:
		yield p
		p = read_packet(f)

def read_all_packets(f):
	return list(read_packets_generator(f))
	

#reader = AdaraBinReader()
#reader.read()
#print(reader.packets[0].get_format_int())
#print(reader.packets[1].get_format_int())
#print(reader.packets[1].get_events())
