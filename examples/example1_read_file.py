from readadara import AdaraFileReader

def compute_total_pcharge(af):
	pc_rtdl_total = 0
	for p in af.packets:
		pc = p.get_charge()
		if type(p).__name__ == "AdaraRTDLPacket":
			pc_rtdl_total += pc
	return pc_rtdl_total

def compute_histograms(af):
	pixid_hist = [0]
	tof_hist = [0]
	for p in af.packets:
		events = p.get_events()
		for e in events:
			pixid, tof = e
			if tof<0 or pixid<0:
				continue
			while len(pixid_hist)<=pixid:
				pixid_hist += [0]*len(pixid_hist)
			while len(tof_hist)<=tof:
				tof_hist += [0]*len(tof_hist)
			pixid_hist[pixid] += 1
			tof_hist[tof] += 1
	return pixid_hist, tof_hist

af = AdaraFileReader("/SNS/users/q8i/bl7_data/ds00000001-s00000001-run-259131.adara")
af.read()

duration = af.packets[-1].get_timestamp() - af.packets[0].get_timestamp()
pc_rtdl_total = compute_total_pcharge(af)
pixid_hist, tof_hist = compute_histograms(af)

print("Duration: ", duration, "seconds")
print("Total counts in pixid histogram:", sum(pixid_hist))
print("Total counts in tof histogram (should be equal):", sum(tof_hist))
print("Total pcharge:", pc_rtdl_total*10**-12)
