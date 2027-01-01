#!/usr/bin/python3
def print_matrix_integer(matrix):
    matrix=[]
    for i in range(3):
        matrix.append([row(i) for row in matrix])
        for i in matrix:
            print("{:d}".format(i), end=" "))
