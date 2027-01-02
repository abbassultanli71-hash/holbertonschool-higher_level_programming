#!/usr/bin/python3
def best_score(a_dictionary):
    if not a_dictionary:
        return None
    max_num = 0
    best = None
    for i in a_dictionary:
        if a_dictionary[i] > max_num:
            max_num = a_dictionary[i]
            best = i
    return best
