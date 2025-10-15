from readadara import AdaraFileReader
import sys

def print_pixel_mapping_table(af):
	count = 0
	for p in af:
		if p.get_format_int() == 0x410201:
			"""
			print("Payload length:",p.get_payload_length())
			print("Num banks:",p.get_num_banks())
			print("Is shorthand?:",p.is_shorthand())
			print("Count:",p.get_count())
			print("Bank ID:",p.get_bank_id())
			print("Base logical ID:",p.get_base_logical_id())
			print("Stopping logical ID:",p.get_stopping_logical_id())
			"""
			print("Payload length:",p.get_payload_length())
			print("Num banks:",p.get_num_banks())
			print("Mapping data:",p.get_mapping_data())
			print(len(p.get_mapping_data()))
			count+=1

	return

#af = AdaraFileReader("/SNS/users/q8i/bl7_data/ds00000001-s00000001-run-259131.adara")
filename = sys.argv[1]
af = AdaraFileReader(filename)
g = af.read_generator()

print_pixel_mapping_table(g)
