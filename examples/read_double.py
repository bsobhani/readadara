from readadara import AdaraFileReader
import sys

def read_doubles(af):
	pv_dict = {}
	for p in af.read_generator():
		t = p.get_format_int()
		if t == 0x800000:
			pv_dict = {**pv_dict, **p.get_pv_dict()}
		if t == 0x800200:
			did = p.get_device_id()
			pid = p.get_variable_id()
			pvd = pv_dict[(did, pid)]
			pv_name = pvd["pv_name"]
			if "pv_connection" in pvd.keys():
				pv_name = pvd["pv_connection"]
			print(pv_name, p.get_value(), p.get_timestamp())

if len(sys.argv) != 2:
	print("usage: python " + sys.argv[0] + " filename")
	print("e.g.: python " + sys.argv[0] + " /SNSlocal/sms/data/20250526/20250526-172144.742437636-run-60441/ds00000001-s00000001-run-60441.adara")
	exit()
filename = sys.argv[1]
af = AdaraFileReader(filename)
af.read()

read_doubles(af)

