from readadara import AdaraFileReader
import sys

def count_events_per_time_bin(af, dt):
	t0 = None
	time_bins = []
	current_total = 0
	for p in af.read_generator():
		t = p.get_timestamp()
		fi = p.get_format_int()
		if t0 is None:
			t0 = t
		if fi == 768:
			pixids = [e[1] for e in p.get_events()]
			pixids = [p for p in pixids if (p & 0x7000000) == 0x7000000 and p>0]
			current_total += len(pixids)
		if t > t0 + dt:
			time_bins.append(current_total)
			current_total = 0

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

