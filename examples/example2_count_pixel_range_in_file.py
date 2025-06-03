from readadara import AdaraFileReader
import sys

def count_pixels_in_range(af, pixel_start, pixel_end):
    count = 0
    for p in af.packets:
        events = p.get_events()
        for e in events:
            pixid, tof = e
            if pixid > pixel_start and pixid <= pixel_end:
                count += 1
    return count

if len(sys.argv) != 4:
	print("usage: python example2_count_pixel_range_in_file.py filename pixelid_start pixelid_end")
	print("e.g.: python example2_count_pixel_range_in_file.py /SNSlocal/sms/data/20250526/20250526-172144.742437636-run-60441/ds00000001-s00000001-run-60441.adara 960000 961077")
	exit()
filename = sys.argv[1]
pixel_start = int(sys.argv[2])
pixel_end = int(sys.argv[3])
af = AdaraFileReader(filename)
af.read()

print(count_pixels_in_range(af, pixel_start, pixel_end))

