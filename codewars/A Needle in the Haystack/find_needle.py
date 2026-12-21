def find_needle(haystack):
    i = 0
    j = 0
    for e in haystack:
        if e == "needle":
            j = i
        i += 1
    return "found the needle at position " + str(j)
