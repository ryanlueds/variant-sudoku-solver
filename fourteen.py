from z3 import *
import time

"""
------------------------------
00 01 02 | 03 04 05 | 06 07 08
10 11 12 | 13 14 15 | 16 17 18
20 21 22 | 23 24 25 | 26 27 28
------------------------------
30 31 32 | 33 34 35 | 36 37 38
40 41 42 | 43 44 45 | 46 47 48
50 51 52 | 53 54 55 | 56 57 58
------------------------------
60 61 62 | 63 64 65 | 66 67 68
70 71 72 | 73 74 75 | 76 77 78
80 81 82 | 83 84 85 | 86 87 88
------------------------------
"""

s=Solver()

cells=[[Int('cell%d%d' % (r, c)) for c in range(9)] for r in range(9)]

# this is important, because otherwise, Z3 will report correct solutions with too big and/or negative numbers in cells
for r in range(9):
	for c in range(9):
		s.add(cells[r][c]>=1)
		s.add(cells[r][c]<=9)

# for all 9 rows
for r in range(9):
	s.add(Distinct(cells[r][0],
		cells[r][1],
		cells[r][2],
		cells[r][3],
		cells[r][4],
		cells[r][5],
		cells[r][6],
		cells[r][7],
		cells[r][8]))

# for all 9 columns
for c in range(9):
	s.add(Distinct(cells[0][c],
		cells[1][c],
		cells[2][c],
		cells[3][c],
		cells[4][c],
		cells[5][c],
		cells[6][c],
		cells[7][c],
		cells[8][c]))

# enumerate all 9 squares
for r in range(0, 9, 3):
	for c in range(0, 9, 3):
		# add constraints for each 3*3 square:
			s.add(Distinct(cells[r+0][c+0],
				cells[r+0][c+1],
				cells[r+0][c+2], 
				cells[r+1][c+0], 
				cells[r+1][c+1], 
				cells[r+1][c+2], 
				cells[r+2][c+0], 
				cells[r+2][c+1], 
				cells[r+2][c+2]))


# source: https://f-puzzles.com/?id=yz8o8s39
# cages are ordered in reading order of sums
cage=[cells[0][2], cells[1][2], cells[2][2], cells[2][3]]
s.add(Distinct(*cage))
s.add(Sum(*cage)==14)

cage=[cells[1][3], cells[1][4], cells[2][4]]
s.add(Distinct(*cage))
s.add(Sum(*cage)==14)

cage=[cells[1][5], cells[2][5], cells[3][5]]
s.add(Distinct(*cage))
s.add(Sum(*cage)==14)

cage=[cells[2][0], cells[2][1], cells[3][1], cells[3][2]]
s.add(Distinct(*cage))
s.add(Sum(*cage)==14)

cage=[cells[2][6], cells[3][6], cells[3][7], cells[4][7]]
s.add(Distinct(*cage))
s.add(Sum(*cage)==14)

cage=[cells[3][3], cells[3][4], cells[4][4], cells[4][5]]
s.add(Distinct(*cage))
s.add(Sum(*cage)==14)

cage=[cells[4][1], cells[5][1], cells[5][2], cells[6][2]]
s.add(Distinct(*cage))
s.add(Sum(*cage)==14)

cage=[cells[5][6], cells[5][7], cells[6][7], cells[6][8]]
s.add(Distinct(*cage))
s.add(Sum(*cage)==14)

cage=[cells[6][5], cells[6][6], cells[7][6], cells[8][6]]
s.add(Distinct(*cage))
s.add(Sum(*cage)==14)

cage=[cells[7][1], cells[8][0], cells[8][1], cells[8][2]]
s.add(Distinct(*cage))
s.add(Sum(*cage)==14)

cage=[cells[7][4], cells[7][5], cells[8][4], cells[8][5]]
s.add(Distinct(*cage))
s.add(Sum(*cage)==14)


#print (s.check())

start_time = time.time()
s.check()
#print (s.model())
m=s.model()
print(f"Solved in {time.time() - start_time:.2f}s\n")

for r in range(9):
	for c in range(9):
		print(str(m[cells[r][c]]) + " ", end="")
	print()

