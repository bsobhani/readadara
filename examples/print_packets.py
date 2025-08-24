from readadara import AdaraFileReader
from datetime import datetime
import sys

def print_packets(af):
	for p in af.read_generator():
		d = p.to_dict()
		d["num_events"] = len(d["events"])
		d["format_int"] = hex(d["format_int"])
		del d["events"]
		print(d)

if len(sys.argv) != 2:
	print("usage: python " +sys.argv[0]+ " filename")
	print("e.g.: python "+sys.argv[0]+" /SNSlocal/sms/data/20250526/20250526-172144.742437636-run-60441/ds00000001-s00000001-run-60441.adara")
	exit()
filename = sys.argv[1]
af = AdaraFileReader(filename)
af.read()

print_packets(af)

