import struct
int_fmt = "<i"
class AdaraRawMutablePacket:
	def __init__(self, data_):
		self.data = data_
	def pack_payload(self):
		return struct.pack(int_fmt, self.data["payload_length"])
	def pack_format_int(self):
		return struct.pack(int_fmt, self.data["format_int"])
	def pack_timestamp_s(self):
		#timestamp_s = int(self.data["timestamp"])
		timestamp_s = self.data["timestamp_s"]
		return struct.pack(int_fmt, timestamp_s)
	def pack_timestamp_ns(self):
		#timestamp_ns = int((self.data["timestamp"]%1)*10**9)
		timestamp_ns = self.data["timestamp_ns"]
		return struct.pack(int_fmt, timestamp_ns)
	def pack_header(self):
		return self.pack_payload() + self.pack_format_int() + self.pack_timestamp_s() + self.pack_timestamp_ns()
	def assemble_bytes(self):
		return self.pack_payload() + self.pack_format_int() + self.pack_timestamp_s() + self.pack_timestamp_ns()

class AdaraRTDLMutablePacket(AdaraRawMutablePacket):
	def pack_pulse_charge_flavor(self):
		pulse_charge = self.data["charge"]
		flavor = self.data["flavor"]
		d = pulse_charge | (flavor << 24)
		return struct.pack(int_fmt, d)
	def pack_cycle_veto_tstat(self):
		cycle = self.data["cycle"]
		veto = self.data["veto_flags"]
		tstat = self.data["tstat"]
		bcy = self.data["bcy"]
		bvt = self.data["bvt"]
		d = cycle | (veto << 10) | (tstat << 22)
		return struct.pack(int_fmt, d)
	def pack_intra_pulse_time(self):
		d = self.data["intra_pulse_time"]
		return struct.pack(int_fmt, d)
	def pack_tof_offset_cor(self):
		tof_offset = self.data["tof_offset"]
		cor = self.data["cor"]
		d = tof_offset | (cor << 31)
		return struct.pack(int_fmt, d)
	def pack_ring_period(self):
		ring_period = self.data["ring_period"]
		d = ring_period | (4 << 24)
		return struct.pack(int_fmt, d)
	def pack_frames(self):
		frames = self.data["frames"]
		frames_bytes = b''
		for frame in frames:
			frame_data = frame["frame_data"]
			fna = frame["fna"]
			d = frame_data | (fna << 24)
			frames_bytes += struct.pack(int_fmt, d)
		return frames_bytes

		
	def assemble_bytes(self):
		print(len(self.pack_header()))
		print(len(self.pack_pulse_charge_flavor()))
		print(len(self.pack_cycle_veto_tstat()))
		print(len(self.pack_intra_pulse_time()))
		print(len(self.pack_tof_offset_cor()))
		print(len(self.pack_ring_period()))
		print(len(self.pack_frames()))
		return self.pack_header() + self.pack_pulse_charge_flavor() + self.pack_cycle_veto_tstat() + self.pack_intra_pulse_time() + self.pack_tof_offset_cor() + self.pack_ring_period() + self.pack_frames()
	
