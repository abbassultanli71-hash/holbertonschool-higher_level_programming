#!/usr/bin/python3
def add_tuple(tuple_a, tuple_b):
    if len(tuple_a) >= 1:
        x = tuple_a[0]
    else:
        x = 0
    if len(tuple_a) >= 2:
        g = tuple_a[1]
    else:
        g = 0
    if len(tuple_b) >= 1:
        y = tuple_b[0]
    else:
        y = 0
    if len(tuple_b) >= 2:
        w = tuple_b[1]
    else:
        w = 0
    return (x + y, g + w)
