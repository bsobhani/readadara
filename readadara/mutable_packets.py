import struct
class AdaraRawMutablePacket:
	def __init__(self, data_):
		self.data = data_
	def pack_payload(self):
		return struct.pack("<d", self.data["payload_length"])
	def pack_format_int(self):
		return struct.pack("<d", self.data["format_int"])
	def pack_timestamp_s(self):
		return struct.pack("<d", self.data["timestamp_s"])
	def pack_timestamp_ns(self):
		return struct.pack("<d", self.data["timestamp_ns"])
	def assemble_bytes(self):
		return self.pack_payload() + self.pack_format_int() + self.pack_timestamp_s() + self.pack_timestamp_ns()
