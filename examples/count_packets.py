from readadara import AdaraFileReader
import sys

def count_packets(af):
	count = 0
	count_types = {}
	count_events = {}
	count_size = {}
	for p in af.read_generator():
		t = p.get_format_int()
		if t not in count_types.keys():
			count_types[t] = 0
			count_events[t] = 0
			count_size[t] = 0
		count_types[t] += 1
		count_events[t] += len(p.get_events())
		count_size[t] += p.get_length()
		count += 1
	for k,v in count_types.items():
		print("{} packets of type {}, ({} events), packet size: {}".format(v,hex(k),count_events[k], count_size[k]))
	print("Total packets:", count)

if len(sys.argv) != 2:
	print("usage: python " +sys.argv[0]+ " filename")
	print("e.g.: python "+sys.argv[0]+" /SNSlocal/sms/data/20250526/20250526-172144.742437636-run-60441/ds00000001-s00000001-run-60441.adara")
	exit()
filename = sys.argv[1]
af = AdaraFileReader(filename)
af.read()

count_packets(af)

