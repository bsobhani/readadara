from readadara import AdaraFileReader
import sys

def count_events_per_time_bin(af, dt):
	t0 = None
	time_bins = []
	current_total = 0
	current_dict = {}
	for p in af.read_generator():
		t = p.get_timestamp()
		fi = p.get_format_int()
		if t0 is None:
			t0 = t
		current_total += len(p.get_events())
		if fi not in current_dict.keys():
			current_dict[fi] = 0
		current_dict[fi] += len(p.get_events())
		if t > t0 + dt:
			#time_bins.append(current_total)
			time_bins.append(current_dict)
			current_total = 0
			current_dict = {}

	print("Num events in each time bin:", time_bins)

if len(sys.argv) != 3:
	print("usage: python " + sys.argv[0] + " time_bin_size filename")
	print("e.g.: python " + sys.argv[0] + " 10 /SNSlocal/sms/data/20250526/20250526-172144.742437636-run-60441/ds00000001-s00000001-run-60441.adara")
	exit()
filename = sys.argv[2]
time_bin = int(sys.argv[1])
af = AdaraFileReader(filename)
af.read()

count_events_per_time_bin(af, time_bin)

