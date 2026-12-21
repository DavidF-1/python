def count_positives_sum_negatives(arr):
	pos = 0
	neg = 0
	final_arr = []
	for e in arr:
		if e > 0:
			pos = pos + 1
		elif e < 0:
			neg = neg + e
	if len(arr) == 0:
		final_arr = []
	else:
		final_arr = [pos, neg]
	return final_arr
