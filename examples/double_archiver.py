from readadara import AdaraFileReader, DoubleArchiver
import sys

def read_doubles(af):
	pv_dict = {}
	double_archiver = DoubleArchiver()
	for p in af.read_generator():
		if p.get_format_int() != 0x800200 and p.get_format_int() != 0x800000:
			print(p)
			continue
		double_archiver.archive_packet(p)
		try:
			pv_name = double_archiver.descriptors.packet_to_pv_name(p)
			print(pv_name, p.get_value())
		except:
			print("exception")



if len(sys.argv) != 2:
	print("usage: python " + sys.argv[0] + " filename")
	print("e.g.: python " + sys.argv[0] + " /SNSlocal/sms/data/20250526/20250526-172144.742437636-run-60441/ds00000001-s00000001-run-60441.adara")
	exit()
filename = sys.argv[1]
af = AdaraFileReader(filename)
af.read()

read_doubles(af)

