from readadara import AdaraFileReader
import sys

def compute_total_pcharge(af):
	pc_rtdl_total = 0
	for p in af:
		pc = p.get_charge()
		if type(p).__name__ == "AdaraRTDLPacket":
			pc_rtdl_total += pc
	return pc_rtdl_total

#af = AdaraFileReader("/SNS/users/q8i/bl7_data/ds00000001-s00000001-run-259131.adara")
filename = sys.argv[1]
af = AdaraFileReader(filename)
g = af.read_generator()

pc_rtdl_total = compute_total_pcharge(g)

print("Total pcharge:", pc_rtdl_total*10**-12)
