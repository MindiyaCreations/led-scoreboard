from socket import socket

PATTERN_A = [
[ 0, 0, 1, 0, 0 ],
[ 0, 1, 0, 1, 0 ],
[ 1, 0, 0, 0, 1 ],
[ 1, 0, 0, 0, 1 ],
[ 1, 1, 1, 1, 1 ],
[ 1, 0, 0, 0, 1 ],
[ 1, 0, 0, 0, 1 ],
]

PATTERN_B  =  [
[ 1, 1, 1, 1, 0  ],
[ 1, 0, 0, 0, 1  ],
[ 1, 0, 0, 0, 1  ],
[ 1, 1, 1, 1, 0  ],
[ 1, 0, 0, 0, 1  ],
[ 1, 0, 0, 0, 1  ],
[ 1, 1, 1, 1, 0  ],
]

PATTERN_C  =  [
[ 0, 1, 1, 1, 0  ],
[ 1, 0, 0, 0, 1  ],
[ 1, 0, 0, 0, 0  ],
[ 1, 0, 0, 0, 0  ],
[ 1, 0, 0, 0, 0  ],
[ 1, 0, 0, 0, 1  ],
[ 0, 1, 1, 1, 0  ],
]

PATTERN_D  =  [
[ 1, 1, 1, 0, 0  ],
[ 1, 0, 0, 1, 0  ],
[ 1, 0, 0, 0, 1  ],
[ 1, 0, 0, 0, 1  ],
[ 1, 0, 0, 0, 1  ],
[ 1, 0, 0, 1, 0  ],
[ 1, 1, 1, 0, 0  ],
]

PATTERN_E  =  [
 [ 1, 1, 1, 1, 1  ],
 [ 1, 0, 0, 0, 0  ],
 [ 1, 0, 0, 0, 0  ],
 [ 1, 1, 1, 1, 0  ],
 [ 1, 0, 0, 0, 0  ],
 [ 1, 0, 0, 0, 0  ],
 [ 1, 1, 1, 1, 1  ]
 ]

PATTERN_F  =  [
 [ 1, 1, 1, 1, 1  ],
 [ 1, 0, 0, 0, 0  ],
 [ 1, 0, 0, 0, 0  ],
 [ 1, 1, 1, 1, 0  ],
 [ 1, 0, 0, 0, 0  ],
 [ 1, 0, 0, 0, 0  ],
 [ 1, 0, 0, 0, 0  ],
 ]

PATTERN_G  =  [
 [ 0, 1, 1, 1, 1  ],
 [ 1, 0, 0, 0, 0  ],
 [ 1, 0, 0, 0, 0  ],
 [ 1, 0, 0, 1, 1  ],
 [ 1, 0, 0, 0, 1  ],
 [ 1, 0, 0, 0, 1  ],
 [ 0, 1, 1, 1, 1  ],
 ]

PATTERN_H  =  [
 [ 1, 0, 0, 0, 1  ],
 [ 1, 0, 0, 0, 1  ],
 [ 1, 0, 0, 0, 1  ],
 [ 1, 1, 1, 1, 1  ],
 [ 1, 0, 0, 0, 1  ],
 [ 1, 0, 0, 0, 1  ],
 [ 1, 0, 0, 0, 1  ]
 ]

PATTERN_I  =  [
 [ 0, 1, 1, 1, 0  ],
 [ 0, 0, 1, 0, 0  ],
 [ 0, 0, 1, 0, 0  ],
 [ 0, 0, 1, 0, 0  ],
 [ 0, 0, 1, 0, 0  ],
 [ 0, 0, 1, 0, 0  ],
 [ 0, 1, 1, 1, 0  ]
 ]

PATTERN_J  =  [
 [ 1, 1, 1, 1, 1  ],
 [ 0, 0, 0, 1, 0  ],
 [ 0, 0, 0, 1, 0  ],
 [ 0, 0, 0, 1, 0  ],
 [ 0, 0, 0, 1, 0  ],
 [ 1, 0, 0, 1, 0  ],
 [ 0, 1, 1, 0, 0  ],
 ]

PATTERN_K  =  [
 [ 1, 0, 0, 0, 1  ],
 [ 1, 0, 0, 1, 0  ],
 [ 1, 0, 1, 0, 0  ],
 [ 1, 1, 0, 0, 0  ],
 [ 1, 0, 1, 0, 0  ],
 [ 1, 0, 0, 1, 0  ],
 [ 1, 0, 0, 0, 1  ],
 ]

PATTERN_L  =  [
 [ 1, 0, 0, 0, 0  ],
 [ 1, 0, 0, 0, 0  ],
 [ 1, 0, 0, 0, 0  ],
 [ 1, 0, 0, 0, 0  ],
 [ 1, 0, 0, 0, 0  ],
 [ 1, 0, 0, 0, 0  ],
 [ 1, 1, 1, 1, 1  ]
 ]

PATTERN_M  =  [
 [ 1, 0, 0, 0, 1  ],
 [ 1, 1, 0, 1, 1  ],
 [ 1, 0, 1, 0, 1  ],
 [ 1, 0, 1, 0, 1  ],
 [ 1, 0, 0, 0, 1  ],
 [ 1, 0, 0, 0, 1  ],
 [ 1, 0, 0, 0, 1  ],
 ]

PATTERN_N  =  [
 [ 1, 0, 0, 0, 1  ],
 [ 1, 0, 0, 0, 1  ],
 [ 1, 1, 0, 0, 1  ],
 [ 1, 0, 1, 0, 1  ],
 [ 1, 0, 0, 1, 1  ],
 [ 1, 0, 0, 0, 1  ],
 [ 1, 0, 0, 0, 1  ],
 ]

PATTERN_O  =  [
 [ 0, 1, 1, 1, 0  ],
 [ 1, 0, 0, 0, 1  ],
 [ 1, 0, 0, 0, 1  ],
 [ 1, 0, 0, 0, 1  ],
 [ 1, 0, 0, 0, 1  ],
 [ 1, 0, 0, 0, 1  ],
 [ 0, 1, 1, 1, 0  ]
 ]

PATTERN_P  =  [
 [ 1, 1, 1, 1, 0  ],
 [ 1, 0, 0, 0, 1  ],
 [ 1, 0, 0, 0, 1  ],
 [ 1, 1, 1, 1, 0  ],
 [ 1, 0, 0, 0, 0  ],
 [ 1, 0, 0, 0, 0  ],
 [ 1, 0, 0, 0, 0  ],
 ]

PATTERN_Q  =  [
 [ 0, 1, 1, 1, 0  ],
 [ 1, 0, 0, 0, 1  ],
 [ 1, 0, 0, 0, 1  ],
 [ 1, 0, 0, 0, 1  ],
 [ 1, 0, 1, 0, 1  ],
 [ 0, 1, 1, 1, 0  ],
 [ 0, 0, 0, 0, 1  ],
 ]

PATTERN_R  =  [
 [ 1, 1, 1, 1, 0  ],
 [ 1, 0, 0, 0, 1  ],
 [ 1, 0, 0, 0, 1  ],
 [ 1, 1, 1, 1, 0  ],
 [ 1, 0, 1, 0, 0  ],
 [ 1, 0, 0, 1, 0  ],
 [ 1, 0, 0, 0, 1  ],
 ]

PATTERN_S  =  [
 [ 0, 1, 1, 1, 0  ],
 [ 1, 0, 0, 0, 1  ],
 [ 1, 0, 0, 0, 0  ],
 [ 0, 1, 1, 1, 0  ],
 [ 0, 0, 0, 0, 1  ],
 [ 1, 0, 0, 0, 1  ],
 [ 0, 1, 1, 1, 0  ],
 ]

PATTERN_T  =  [
 [ 1, 1, 1, 1, 1  ],
 [ 0, 0, 1, 0, 0  ],
 [ 0, 0, 1, 0, 0  ],
 [ 0, 0, 1, 0, 0  ],
 [ 0, 0, 1, 0, 0  ],
 [ 0, 0, 1, 0, 0  ],
 [ 0, 0, 1, 0, 0  ],
 ]

PATTERN_U  =  [
 [ 1, 0, 0, 0, 1  ],
 [ 1, 0, 0, 0, 1  ],
 [ 1, 0, 0, 0, 1  ],
 [ 1, 0, 0, 0, 1  ],
 [ 1, 0, 0, 0, 1  ],
 [ 1, 0, 0, 0, 1  ],
 [ 0, 1, 1, 1, 0  ]
 ]

PATTERN_V  =  [
 [ 1, 0, 0, 0, 1  ],
 [ 1, 0, 0, 0, 1  ],
 [ 1, 0, 0, 0, 1  ],
 [ 1, 0, 0, 0, 1  ],
 [ 1, 0, 0, 0, 1  ],
 [ 0, 1, 0, 1, 0  ],
 [ 0, 0, 1, 0, 0  ]
 ]

PATTERN_W  =  [
 [ 1, 0, 0, 0, 1  ],
 [ 1, 0, 0, 0, 1  ],
 [ 1, 0, 0, 0, 1  ],
 [ 1, 0, 1, 0, 1  ],
 [ 1, 0, 1, 0, 1  ],
 [ 1, 1, 0, 1, 1  ],
 [ 1, 0, 0, 0, 1  ],
 ]

PATTERN_X  =  [
 [ 1, 0, 0, 0, 1  ],
 [ 1, 0, 0, 0, 1  ],
 [ 0, 1, 0, 1, 0  ],
 [ 0, 0, 1, 0, 0  ],
 [ 0, 1, 0, 1, 0  ],
 [ 1, 0, 0, 0, 1  ],
 [ 1, 0, 0, 0, 1  ]
 ]

PATTERN_Y  =  [
 [ 1, 0, 0, 0, 1  ],
 [ 1, 0, 0, 0, 1  ],
 [ 0, 1, 0, 1, 0  ],
 [ 0, 0, 1, 0, 0  ],
 [ 0, 0, 1, 0, 0  ],
 [ 0, 0, 1, 0, 0  ],
 [ 0, 0, 1, 0, 0  ]
 ]

PATTERN_Z  =  [
 [ 1, 1, 1, 1, 1  ],
 [ 0, 0, 0, 0, 1  ],
 [ 0, 0, 0, 1, 0  ],
 [ 0, 0, 1, 0, 0  ],
 [ 0, 1, 0, 0, 0  ],
 [ 1, 0, 0, 0, 0  ],
 [ 1, 1, 1, 1, 1  ]
 ]

PATTERN_1  =  [
 [ 0, 0, 1, 0, 0  ],
 [ 1, 1, 1, 0, 0  ],
 [ 0, 0, 1, 0, 0  ],
 [ 0, 0, 1, 0, 0  ],
 [ 0, 0, 1, 0, 0  ],
 [ 0, 0, 1, 0, 0  ],
 [ 1, 1, 1, 1, 1  ],
 ]

PATTERN_2   =  [
 [ 0, 1, 1, 1, 0  ],
 [ 1, 0, 0, 0, 1  ],
 [ 0, 0, 0, 0, 1  ],
 [ 0, 0, 0, 1, 0  ],
 [ 0, 1, 0, 0, 0  ],
 [ 1, 0, 0, 0, 0  ],
 [ 1, 1, 1, 1, 1  ],
 ]

PATTERN_3  =  [
 [ 0, 1, 1, 1, 0  ],
 [ 1, 0, 0, 0, 1  ],
 [ 0, 0, 0, 0, 1  ],
 [ 0, 0, 1, 1, 0  ],
 [ 0, 0, 0, 0, 1  ],
 [ 1, 0, 0, 0, 1  ],
 [ 0, 1, 1, 1, 0  ],
 ]

PATTERN_4   =  [
 [ 0, 0, 0, 1, 0  ],
 [ 0, 0, 1, 1, 0  ],
 [ 0, 1, 0, 1, 0  ],
 [ 1, 0, 0, 1, 0  ],
 [ 1, 1, 1, 1, 1  ],
 [ 0, 0, 0, 1, 0  ],
 [ 0, 0, 0, 1, 0  ],
 ]

PATTERN_5   =  [
 [ 1, 1, 1, 1, 1  ],
 [ 1, 0, 0, 0, 0  ],
 [ 1, 1, 1, 1, 0  ],
 [ 0, 0, 0, 0, 1  ],
 [ 0, 0, 0, 0, 1  ],
 [ 1, 0, 0, 0, 1  ],
 [ 0, 1, 1, 1, 0  ],
 ]

PATTERN_6   =  [
 [ 0, 1, 1, 1, 0  ],
 [ 1, 0, 0, 0, 1  ],
 [ 1, 0, 0, 0, 0  ],
 [ 1, 1, 1, 1, 0  ],
 [ 1, 0, 0, 0, 1  ],
 [ 1, 0, 0, 0, 1  ],
 [ 0, 1, 1, 1, 0  ],
 ]

PATTERN_7   =  [
 [ 1, 1, 1, 1, 1  ],
 [ 0, 0, 0, 0, 1  ],
 [ 0, 0, 0, 1, 0  ],
 [ 0, 0, 1, 0, 0  ],
 [ 0, 0, 1, 0, 0  ],
 [ 0, 0, 1, 0, 0  ],
 [ 0, 0, 1, 0, 0  ],
 ]

PATTERN_8   =  [
 [ 0, 1, 1, 1, 0  ],
 [ 1, 0, 0, 0, 1  ],
 [ 1, 0, 0, 0, 1  ],
 [ 0, 1, 1, 1, 0  ],
 [ 1, 0, 0, 0, 1  ],
 [ 1, 0, 0, 0, 1  ],
 [ 0, 1, 1, 1, 0  ],
 ]

PATTERN_9   =  [
 [ 0, 1, 1, 1, 0  ],
 [ 1, 0, 0, 0, 1  ],
 [ 1, 0, 0, 0, 1  ],
 [ 0, 1, 1, 1, 1  ],
 [ 0, 0, 0, 0, 1  ],
 [ 1, 0, 0, 0, 1  ],
 [ 0, 1, 1, 1, 0  ],
 ]

PATTERN_0   =  [
 [ 0, 1, 1, 1, 0  ],
 [ 1, 0, 0, 0, 1  ],
 [ 1, 0, 0, 0, 1  ],
 [ 1, 0, 0, 0, 1  ],
 [ 1, 0, 0, 0, 1  ],
 [ 1, 0, 0, 0, 1  ],
 [ 0, 1, 1, 1, 0  ],
 ]

PATTERN_dot   =  [
 [ 0, 0, 0, 0, 0  ],
 [ 0, 0, 0, 0, 0  ],
 [ 0, 0, 0, 0, 0  ],
 [ 0, 0, 0, 0, 0  ],
 [ 0, 0, 0, 0, 0  ],
 [ 0, 0, 0, 0, 0  ],
 [ 0, 0, 1, 0, 0  ],
 ]

PATTERN_comma   =  [
 [ 0, 0, 0, 0, 0  ],
 [ 0, 0, 0, 0, 0  ],
 [ 0, 0, 0, 0, 0  ],
 [ 0, 0, 0, 0, 0  ],
 [ 0, 0, 1, 0, 0  ],
 [ 0, 0, 1, 0, 0  ],
 [ 0, 1, 1, 0, 0  ],
 ]

PATTERN_space   =  [
 [ 0, 0, 0, 0, 0  ],
 [ 0, 0, 0, 0, 0  ],
 [ 0, 0, 0, 0, 0  ],
 [ 0, 0, 0, 0, 0  ],
 [ 0, 0, 0, 0, 0  ],
 [ 0, 0, 0, 0, 0  ],
 [ 0, 0, 0, 0, 0  ],
 ]

Display = [[[0 for k in range(3)] for j in range(60)] for i in range(7)]
import socket
import sys

def setDisplay(input,pos,R,G,B):
	pos = int(pos)
	R = int(R)
	G = int(G)
	B = int(B)
	if(input == 'A'):
		for c in range(0,7,+1):
			for r in range(0, 5, +1):
				if(PATTERN_A[c][r] == 1):
					Display[c][r + pos][0] = bytes([R])
					Display[c][r + pos][1] = bytes([G])
					Display[c][r + pos][2] = bytes([B])
				else:
					Display[c][r + pos][0] = bytes([0])
					Display[c][r + pos][1] = bytes([0])
					Display[c][r + pos][2] = bytes([0])
	elif (input == 'B'):
		for c in range(0, 7, +1):
			for r in range(0, 5, +1):
				if (PATTERN_B[c][r] == 1):
					Display[c][r + pos][0] = bytes([R])
					Display[c][r + pos][1] = bytes([G])
					Display[c][r + pos][2] = bytes([B])
				else:
					Display[c][r + pos][0] = bytes([0])
					Display[c][r + pos][1] = bytes([0])
					Display[c][r + pos][2] = bytes([0])
	elif (input == 'C'):
		for c in range(0, 7, +1):
			for r in range(0, 5, +1):
				if (PATTERN_C[c][r] == 1):
					Display[c][r + pos][0] = bytes([R])
					Display[c][r + pos][1] = bytes([G])
					Display[c][r + pos][2] = bytes([B])
				else:
					Display[c][r + pos][0] = bytes([0])
					Display[c][r + pos][1] = bytes([0])
					Display[c][r + pos][2] = bytes([0])
	elif (input == 'D'):
		for c in range(0, 7, +1):
			for r in range(0, 5, +1):
				if (PATTERN_D[c][r] == 1):
					Display[c][r + pos][0] = bytes([R])
					Display[c][r + pos][1] = bytes([G])
					Display[c][r + pos][2] = bytes([B])
				else:
					Display[c][r + pos][0] = bytes([0])
					Display[c][r + pos][1] = bytes([0])
					Display[c][r + pos][2] = bytes([0])
	elif (input == 'E'):
		for c in range(0, 7, +1):
			for r in range(0, 5, +1):
				if (PATTERN_E[c][r] == 1):
					Display[c][r + pos][0] = bytes([R])
					Display[c][r + pos][1] = bytes([G])
					Display[c][r + pos][2] = bytes([B])
				else:
					Display[c][r + pos][0] = bytes([0])
					Display[c][r + pos][1] = bytes([0])
					Display[c][r + pos][2] = bytes([0])
	elif (input == 'F'):
		for c in range(0, 7, +1):
			for r in range(0, 5, +1):
				if (PATTERN_F[c][r] == 1):
					Display[c][r + pos][0] = bytes([R])
					Display[c][r + pos][1] = bytes([G])
					Display[c][r + pos][2] = bytes([B])
				else:
					Display[c][r + pos][0] = bytes([0])
					Display[c][r + pos][1] = bytes([0])
					Display[c][r + pos][2] = bytes([0])
	elif (input == 'G'):
		for c in range(0, 7, +1):
			for r in range(0, 5, +1):
				if (PATTERN_G[c][r] == 1):
					Display[c][r + pos][0] = bytes([R])
					Display[c][r + pos][1] = bytes([G])
					Display[c][r + pos][2] = bytes([B])
				else:
					Display[c][r + pos][0] = bytes([0])
					Display[c][r + pos][1] = bytes([0])
					Display[c][r + pos][2] = bytes([0])
	elif (input == 'H'):
		for c in range(0, 7, +1):
			for r in range(0, 5, +1):
				if (PATTERN_H[c][r] == 1):
					Display[c][r + pos][0] = bytes([R])
					Display[c][r + pos][1] = bytes([G])
					Display[c][r + pos][2] = bytes([B])
				else:
					Display[c][r + pos][0] = bytes([0])
					Display[c][r + pos][1] = bytes([0])
					Display[c][r + pos][2] = bytes([0])
	elif (input == 'I'):
		for c in range(0, 7, +1):
			for r in range(0, 5, +1):
				if (PATTERN_I[c][r] == 1):
					Display[c][r + pos][0] = bytes([R])
					Display[c][r + pos][1] = bytes([G])
					Display[c][r + pos][2] = bytes([B])
				else:
					Display[c][r + pos][0] = bytes([0])
					Display[c][r + pos][1] = bytes([0])
					Display[c][r + pos][2] = bytes([0])
	elif (input == 'J'):
		for c in range(0, 7, +1):
			for r in range(0, 5, +1):
				if (PATTERN_J[c][r] == 1):
					Display[c][r + pos][0] = bytes([R])
					Display[c][r + pos][1] = bytes([G])
					Display[c][r + pos][2] = bytes([B])
				else:
					Display[c][r + pos][0] = bytes([0])
					Display[c][r + pos][1] = bytes([0])
					Display[c][r + pos][2] = bytes([0])
	elif (input == 'K'):
		for c in range(0, 7, +1):
			for r in range(0, 5, +1):
				if (PATTERN_K[c][r] == 1):
					Display[c][r + pos][0] = bytes([R])
					Display[c][r + pos][1] = bytes([G])
					Display[c][r + pos][2] = bytes([B])
				else:
					Display[c][r + pos][0] = bytes([0])
					Display[c][r + pos][1] = bytes([0])
					Display[c][r + pos][2] = bytes([0])
	elif (input == 'L'):
		for c in range(0, 7, +1):
			for r in range(0, 5, +1):
				if (PATTERN_L[c][r] == 1):
					Display[c][r + pos][0] = bytes([R])
					Display[c][r + pos][1] = bytes([G])
					Display[c][r + pos][2] = bytes([B])
				else:
					Display[c][r + pos][0] = bytes([0])
					Display[c][r + pos][1] = bytes([0])
					Display[c][r + pos][2] = bytes([0])
	elif (input == 'M'):
		for c in range(0, 7, +1):
			for r in range(0, 5, +1):
				if (PATTERN_M[c][r] == 1):
					Display[c][r + pos][0] = bytes([R])
					Display[c][r + pos][1] = bytes([G])
					Display[c][r + pos][2] = bytes([B])
				else:
					Display[c][r + pos][0] = bytes([0])
					Display[c][r + pos][1] = bytes([0])
					Display[c][r + pos][2] = bytes([0])
	elif (input == 'N'):
		for c in range(0, 7, +1):
			for r in range(0, 5, +1):
				if (PATTERN_N[c][r] == 1):
					Display[c][r + pos][0] = bytes([R])
					Display[c][r + pos][1] = bytes([G])
					Display[c][r + pos][2] = bytes([B])
				else:
					Display[c][r + pos][0] = bytes([0])
					Display[c][r + pos][1] = bytes([0])
					Display[c][r + pos][2] = bytes([0])
	elif (input == 'O'):
		for c in range(0, 7, +1):
			for r in range(0, 5, +1):
				if (PATTERN_O[c][r] == 1):
					Display[c][r + pos][0] = bytes([R])
					Display[c][r + pos][1] = bytes([G])
					Display[c][r + pos][2] = bytes([B])
				else:
					Display[c][r + pos][0] = bytes([0])
					Display[c][r + pos][1] = bytes([0])
					Display[c][r + pos][2] = bytes([0])
	elif (input == 'P'):
		for c in range(0, 7, +1):
			for r in range(0, 5, +1):
				if (PATTERN_P[c][r] == 1):
					Display[c][r + pos][0] = bytes([R])
					Display[c][r + pos][1] = bytes([G])
					Display[c][r + pos][2] = bytes([B])
				else:
					Display[c][r + pos][0] = bytes([0])
					Display[c][r + pos][1] = bytes([0])
					Display[c][r + pos][2] = bytes([0])
	elif (input == 'Q'):
		for c in range(0, 7, +1):
			for r in range(0, 5, +1):
				if (PATTERN_Q[c][r] == 1):
					Display[c][r + pos][0] = bytes([R])
					Display[c][r + pos][1] = bytes([G])
					Display[c][r + pos][2] = bytes([B])
				else:
					Display[c][r + pos][0] = bytes([0])
					Display[c][r + pos][1] = bytes([0])
					Display[c][r + pos][2] = bytes([0])
	elif (input == 'R'):
		for c in range(0, 7, +1):
			for r in range(0, 5, +1):
				if (PATTERN_R[c][r] == 1):
					Display[c][r + pos][0] = bytes([R])
					Display[c][r + pos][1] = bytes([G])
					Display[c][r + pos][2] = bytes([B])
				else:
					Display[c][r + pos][0] = bytes([0])
					Display[c][r + pos][1] = bytes([0])
					Display[c][r + pos][2] = bytes([0])
	elif (input == 'S'):
		for c in range(0, 7, +1):
			for r in range(0, 5, +1):
				if (PATTERN_S[c][r] == 1):
					Display[c][r + pos][0] = bytes([R])
					Display[c][r + pos][1] = bytes([G])
					Display[c][r + pos][2] = bytes([B])
				else:
					Display[c][r + pos][0] = bytes([0])
					Display[c][r + pos][1] = bytes([0])
					Display[c][r + pos][2] = bytes([0])
	elif (input == 'T'):
		for c in range(0, 7, +1):
			for r in range(0, 5, +1):
				if (PATTERN_T[c][r] == 1):
					Display[c][r + pos][0] = bytes([R])
					Display[c][r + pos][1] = bytes([G])
					Display[c][r + pos][2] = bytes([B])
				else:
					Display[c][r + pos][0] = bytes([0])
					Display[c][r + pos][1] = bytes([0])
					Display[c][r + pos][2] = bytes([0])
	elif (input == 'U'):
		for c in range(0, 7, +1):
			for r in range(0, 5, +1):
				if (PATTERN_U[c][r] == 1):
					Display[c][r + pos][0] = bytes([R])
					Display[c][r + pos][1] = bytes([G])
					Display[c][r + pos][2] = bytes([B])
				else:
					Display[c][r + pos][0] = bytes([0])
					Display[c][r + pos][1] = bytes([0])
					Display[c][r + pos][2] = bytes([0])
	elif (input == 'V'):
		for c in range(0, 7, +1):
			for r in range(0, 5, +1):
				if (PATTERN_V[c][r] == 1):
					Display[c][r + pos][0] = bytes([R])
					Display[c][r + pos][1] = bytes([G])
					Display[c][r + pos][2] = bytes([B])
				else:
					Display[c][r + pos][0] = bytes([0])
					Display[c][r + pos][1] = bytes([0])
					Display[c][r + pos][2] = bytes([0])
	elif (input == 'W'):
		for c in range(0, 7, +1):
			for r in range(0, 5, +1):
				if (PATTERN_W[c][r] == 1):
					Display[c][r + pos][0] = bytes([R])
					Display[c][r + pos][1] = bytes([G])
					Display[c][r + pos][2] = bytes([B])
				else:
					Display[c][r + pos][0] = bytes([0])
					Display[c][r + pos][1] = bytes([0])
					Display[c][r + pos][2] = bytes([0])
	elif (input == 'X'):
		for c in range(0, 7, +1):
			for r in range(0, 5, +1):
				if (PATTERN_X[c][r] == 1):
					Display[c][r + pos][0] = bytes([R])
					Display[c][r + pos][1] = bytes([G])
					Display[c][r + pos][2] = bytes([B])
				else:
					Display[c][r + pos][0] = bytes([0])
					Display[c][r + pos][1] = bytes([0])
					Display[c][r + pos][2] = bytes([0])
	elif (input == 'Y'):
		for c in range(0, 7, +1):
			for r in range(0, 5, +1):
				if (PATTERN_Y[c][r] == 1):
					Display[c][r + pos][0] = bytes([R])
					Display[c][r + pos][1] = bytes([G])
					Display[c][r + pos][2] = bytes([B])
				else:
					Display[c][r + pos][0] = bytes([0])
					Display[c][r + pos][1] = bytes([0])
					Display[c][r + pos][2] = bytes([0])
	elif (input == 'Z'):
		for c in range(0, 7, +1):
			for r in range(0, 5, +1):
				if (PATTERN_Z[c][r] == 1):
					Display[c][r + pos][0] = bytes([R])
					Display[c][r + pos][1] = bytes([G])
					Display[c][r + pos][2] = bytes([B])
				else:
					Display[c][r + pos][0] = bytes([0])
					Display[c][r + pos][1] = bytes([0])
					Display[c][r + pos][2] = bytes([0])
	elif (input == '0'):
		for c in range(0, 7, +1):
			for r in range(0, 5, +1):
				if (PATTERN_0[c][r] == 1):
					Display[c][r + pos][0] = bytes([R])
					Display[c][r + pos][1] = bytes([G])
					Display[c][r + pos][2] = bytes([B])
				else:
					Display[c][r + pos][0] = bytes([0])
					Display[c][r + pos][1] = bytes([0])
					Display[c][r + pos][2] = bytes([0])
	elif (input == '1'):
		for c in range(0, 7, +1):
			for r in range(0, 5, +1):
				if (PATTERN_1[c][r] == 1):
					Display[c][r + pos][0] = bytes([R])
					Display[c][r + pos][1] = bytes([G])
					Display[c][r + pos][2] = bytes([B])
				else:
					Display[c][r + pos][0] = bytes([0])
					Display[c][r + pos][1] = bytes([0])
					Display[c][r + pos][2] = bytes([0])
	elif (input == '2'):
		for c in range(0, 7, +1):
			for r in range(0, 5, +1):
				if (PATTERN_2[c][r] == 1):
					Display[c][r + pos][0] = bytes([R])
					Display[c][r + pos][1] = bytes([G])
					Display[c][r + pos][2] = bytes([B])
				else:
					Display[c][r + pos][0] = bytes([0])
					Display[c][r + pos][1] = bytes([0])
					Display[c][r + pos][2] = bytes([0])
	elif (input == '3'):
		for c in range(0, 7, +1):
			for r in range(0, 5, +1):
				if (PATTERN_3[c][r] == 1):
					Display[c][r + pos][0] = bytes([R])
					Display[c][r + pos][1] = bytes([G])
					Display[c][r + pos][2] = bytes([B])
				else:
					Display[c][r + pos][0] = bytes([0])
					Display[c][r + pos][1] = bytes([0])
					Display[c][r + pos][2] = bytes([0])
	elif (input == '4'):
		for c in range(0, 7, +1):
			for r in range(0, 5, +1):
				if (PATTERN_4[c][r] == 1):
					Display[c][r + pos][0] = bytes([R])
					Display[c][r + pos][1] = bytes([G])
					Display[c][r + pos][2] = bytes([B])
				else:
					Display[c][r + pos][0] = bytes([0])
					Display[c][r + pos][1] = bytes([0])
					Display[c][r + pos][2] = bytes([0])
	elif (input == '5'):
		for c in range(0, 7, +1):
			for r in range(0, 5, +1):
				if (PATTERN_5[c][r] == 1):
					Display[c][r + pos][0] = bytes([R])
					Display[c][r + pos][1] = bytes([G])
					Display[c][r + pos][2] = bytes([B])
				else:
					Display[c][r + pos][0] = bytes([0])
					Display[c][r + pos][1] = bytes([0])
					Display[c][r + pos][2] = bytes([0])
	elif (input == '6'):
		for c in range(0, 7, +1):
			for r in range(0, 5, +1):
				if (PATTERN_6[c][r] == 1):
					Display[c][r + pos][0] = bytes([R])
					Display[c][r + pos][1] = bytes([G])
					Display[c][r + pos][2] = bytes([B])
				else:
					Display[c][r + pos][0] = bytes([0])
					Display[c][r + pos][1] = bytes([0])
					Display[c][r + pos][2] = bytes([0])
	elif (input == '7'):
		for c in range(0, 7, +1):
			for r in range(0, 5, +1):
				if (PATTERN_7[c][r] == 1):
					Display[c][r + pos][0] = bytes([R])
					Display[c][r + pos][1] = bytes([G])
					Display[c][r + pos][2] = bytes([B])
				else:
					Display[c][r + pos][0] = bytes([0])
					Display[c][r + pos][1] = bytes([0])
					Display[c][r + pos][2] = bytes([0])
	elif (input == '8'):
		for c in range(0, 7, +1):
			for r in range(0, 5, +1):
				if (PATTERN_8[c][r] == 1):
					Display[c][r + pos][0] = bytes([R])
					Display[c][r + pos][1] = bytes([G])
					Display[c][r + pos][2] = bytes([B])
				else:
					Display[c][r + pos][0] = bytes([0])
					Display[c][r + pos][1] = bytes([0])
					Display[c][r + pos][2] = bytes([0])
	elif (input == '9'):
		for c in range(0, 7, +1):
			for r in range(0, 5, +1):
				if (PATTERN_9[c][r] == 1):
					Display[c][r + pos][0] = bytes([R])
					Display[c][r + pos][1] = bytes([G])
					Display[c][r + pos][2] = bytes([B])
				else:
					Display[c][r + pos][0] = bytes([0])
					Display[c][r + pos][1] = bytes([0])
					Display[c][r + pos][2] = bytes([0])
	elif (input == '.'):
		for c in range(0, 7, +1):
			for r in range(0, 5, +1):
				if (PATTERN_dot[c][r] == 1):
					Display[c][r + pos][0] = bytes([R])
					Display[c][r + pos][1] = bytes([G])
					Display[c][r + pos][2] = bytes([B])
				else:
					Display[c][r + pos][0] = bytes([0])
					Display[c][r + pos][1] = bytes([0])
					Display[c][r + pos][2] = bytes([0])
	elif (input == ','):
		for c in range(0, 7, +1):
			for r in range(0, 5, +1):
				if (PATTERN_comma[c][r] == 1):
					Display[c][r + pos][0] = bytes([R])
					Display[c][r + pos][1] = bytes([G])
					Display[c][r + pos][2] = bytes([B])
				else:
					Display[c][r + pos][0] = bytes([0])
					Display[c][r + pos][1] = bytes([0])
					Display[c][r + pos][2] = bytes([0])
	elif (input == ' '):
		for c in range(0, 7, +1):
			for r in range(0, 5, +1):
				if (PATTERN_space[c][r] == 1):
					Display[c][r + pos][0] = bytes([R])
					Display[c][r + pos][1] = bytes([G])
					Display[c][r + pos][2] = bytes([B])
				else:
					Display[c][r + pos][0] = bytes([0])
					Display[c][r + pos][1] = bytes([0])
					Display[c][r + pos][2] = bytes([0])

def ResetDisplay():
	for c in range (0,7,+1):
		for r in range(0,60,+1):
			for l in range(0,3,+1):
				Display[c][r][l] = bytes([0])

BattingName = [[0 for k in range(4)] for j in range(8)]
BowlingName = [[0 for k in range(4)] for j in range(8)]
BattingScore = [[0 for k in range(4)] for j in range(3)]
BowlingScore = [[0 for k in range(4)] for j in range(3)]
Overs = [[0 for k in range(4)] for j in range(2)]
Wickets = [[0 for k in range(4)] for j in range(2)]
Ad = [[0 for k in range(4)] for j in range(22)]

def SendBattingName():
    Sending = 0
    for i in range(0,8,+1):
        for h in range(1,4,+1):
            BattingName[i][h] = int(BattingName[i][h])
            if((BattingName[i][h] >= 0) and ((BattingName[i][h] <= 255))):
                Sending = 0
            else:
                return -1
    for i in range(0,8,+1):
        if (((ord(BattingName[i][0]) >= 65) and (ord(BattingName[i][0]) <= 90)) or (
                (ord(BattingName[i][0]) >= 48) and (ord(BattingName[i][0]) <= 57)) or (ord(BattingName[i][0]) == 32) or (
                ord(BattingName[i][0]) == 46) or (ord(BattingName[i][0]) == 44)):
            Sending = 0
        else:
            return -1

    ResetDisplay()
    setDisplay(BattingName[0][0], 0, BattingName[0][1], BattingName[0][2], BattingName[0][3])
    setDisplay(BattingName[1][0], 6, BattingName[1][1], BattingName[1][2], BattingName[1][3])
    setDisplay(BattingName[2][0], 12, BattingName[2][1], BattingName[2][2], BattingName[2][3])
    HOST, PORT = "10.0.0.1", 80
    final = bytearray()
    final = final + bytes([0])
    for c in range(0, 7, +1):
        for r in range(0, 18, +1):
            for l in range(0, 3, +1):
                final = final + Display[c][r][l]
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.connect((HOST, PORT))
        sock.send(final)
        received = str(sock.recv(1024), "utf-8")

    ResetDisplay()
    setDisplay(BattingName[3][0], 0, BattingName[3][1], BattingName[3][2], BattingName[3][3])
    setDisplay(BattingName[4][0], 6, BattingName[4][1], BattingName[4][2], BattingName[4][3])
    setDisplay(BattingName[5][0], 12, BattingName[5][1], BattingName[5][2], BattingName[5][3])
    HOST, PORT = "10.0.0.1", 80
    final = bytearray()
    final = final + bytes([1])
    for c in range(0, 7, +1):
        for r in range(0, 18, +1):
            for l in range(0, 3, +1):
                final = final + Display[c][r][l]
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.connect((HOST, PORT))
        sock.send(final)
        received = str(sock.recv(1024), "utf-8")

    ResetDisplay()
    setDisplay(BattingName[6][0], 0, BattingName[6][1], BattingName[6][2], BattingName[6][3])
    setDisplay(BattingName[7][0], 6, BattingName[7][1], BattingName[7][2], BattingName[7][3])
    HOST, PORT = "10.0.0.1", 80
    final = bytearray()
    final = final + bytes([2])
    for c in range(0, 7, +1):
        for r in range(0, 11, +1):
            for l in range(0, 3, +1):
                final = final + Display[c][r][l]
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.connect((HOST, PORT))
        sock.send(final)
        received = str(sock.recv(1024), "utf-8")
    return 0

def SendBowlingName():
    Sending = 0
    for i in range(0, 8, +1):
        for h in range(1, 4, +1):
            BowlingName[i][h] = int(BowlingName[i][h])
            if ((BowlingName[i][h] >= 0) and ((BowlingName[i][h] <= 255))):
                Sending = 0
            else:
                return -1
    for i in range(0, 8, +1):
        if (((ord(BowlingName[i][0]) >= 65) and (ord(BowlingName[i][0]) <= 90)) or (
                (ord(BowlingName[i][0]) >= 48) and (ord(BowlingName[i][0]) <= 57)) or (ord(BowlingName[i][0]) == 32) or (
                ord(BowlingName[i][0]) == 46) or (ord(BowlingName[i][0]) == 44)):
            Sending = 0
        else:
            return -1

    ResetDisplay()
    setDisplay(BowlingName[0][0], 0, BowlingName[0][1], BowlingName[0][2], BowlingName[0][3])
    setDisplay(BowlingName[1][0], 6, BowlingName[1][1], BowlingName[1][2], BowlingName[1][3])
    setDisplay(BowlingName[2][0], 12, BowlingName[2][1], BowlingName[2][2], BowlingName[2][3])
    HOST, PORT = "10.0.0.1", 80
    final = bytearray()
    final = final + bytes([3])
    for c in range(0, 7, +1):
        for r in range(0, 18, +1):
            for l in range(0, 3, +1):
                final = final + Display[c][r][l]
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.connect((HOST, PORT))
        sock.send(final)
        received = str(sock.recv(1024), "utf-8")

    ResetDisplay()
    setDisplay(BowlingName[3][0], 0, BowlingName[3][1], BowlingName[3][2], BowlingName[3][3])
    setDisplay(BowlingName[4][0], 6, BowlingName[4][1], BowlingName[4][2], BowlingName[4][3])
    setDisplay(BowlingName[5][0], 12, BowlingName[5][1], BowlingName[5][2], BowlingName[5][3])
    HOST, PORT = "10.0.0.1", 80
    final = bytearray()
    final = final + bytes([4])
    for c in range(0, 7, +1):
        for r in range(0, 18, +1):
            for l in range(0, 3, +1):
                final = final + Display[c][r][l]
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.connect((HOST, PORT))
        sock.send(final)
        received = str(sock.recv(1024), "utf-8")
    ResetDisplay()

    setDisplay(BowlingName[6][0], 0, BowlingName[6][1], BowlingName[6][2], BowlingName[6][3])
    setDisplay(BowlingName[7][0], 6, BowlingName[7][1], BowlingName[7][2], BowlingName[7][3])
    HOST, PORT = "10.0.0.1", 80
    final = bytearray()
    final = final + bytes([5])
    for c in range(0, 7, +1):
        for r in range(0, 11, +1):
            for l in range(0, 3, +1):
                final = final + Display[c][r][l]
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.connect((HOST, PORT))
        sock.send(final)
        received = str(sock.recv(1024), "utf-8")
    return 0

def SendBattingScore():
    Sending = 0
    for i in range(0, 3, +1):
        for h in range(1, 4, +1):
            BattingScore[i][h] = int(BattingScore[i][h])
            if ((BattingScore[i][h] >= 0) and ((BattingScore[i][h] <= 255))):
                Sending = 0
            else:
                return -1
    for i in range(0, 3, +1):
        if (((ord(BattingScore[i][0]) >= 65) and (ord(BattingScore[i][0]) <= 90)) or (
                (ord(BattingScore[i][0]) >= 48) and (ord(BattingScore[i][0]) <= 57)) or (ord(BattingScore[i][0]) == 32) or (
                ord(BattingScore[i][0]) == 46) or (ord(BattingScore[i][0]) == 44)):
            Sending = 0
        else:
            return -1

    ResetDisplay()
    setDisplay(BattingScore[0][0], 0, BattingScore[0][1], BattingScore[0][2], BattingScore[0][3])
    setDisplay(BattingScore[1][0], 6, BattingScore[1][1], BattingScore[1][2], BattingScore[1][3])
    setDisplay(BattingScore[2][0], 12, BattingScore[2][1], BattingScore[2][2], BattingScore[2][3])
    HOST, PORT = "10.0.0.1", 80
    final = bytearray()
    final = final + bytes([7])
    for c in range(0, 7, +1):
        for r in range(0, 18, +1):
            for l in range(0, 3, +1):
                final = final + Display[c][r][l]
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.connect((HOST, PORT))
        sock.send(final)
        received = str(sock.recv(1024), "utf-8")
    return 0

def SendBowlingScore():
    Sending = 0
    for i in range(0, 3, +1):
        for h in range(1, 4, +1):
            BowlingScore[i][h] = int(BowlingScore[i][h])
            if ((BowlingScore[i][h] >= 0) and ((BowlingScore[i][h] <= 255))):
                Sending = 0
            else:
                return -1
    for i in range(0, 3, +1):
        if (((ord(BattingScore[i][0]) >= 65) and (ord(BattingScore[i][0]) <= 90)) or (
                (ord(BattingScore[i][0]) >= 48) and (ord(BattingScore[i][0]) <= 57)) or (ord(BattingScore[i][0]) == 32) or (
                ord(BattingScore[i][0]) == 46) or (ord(BattingScore[i][0]) == 44)):
            Sending = 0
        else:
            return -1

    ResetDisplay()
    setDisplay(BowlingScore[0][0], 0, BowlingScore[0][1], BowlingScore[0][2], BowlingScore[0][3])
    setDisplay(BowlingScore[1][0], 6, BowlingScore[1][1], BowlingScore[1][2], BowlingScore[1][3])
    setDisplay(BowlingScore[2][0], 12, BowlingScore[2][1], BowlingScore[2][2], BowlingScore[2][3])
    HOST, PORT = "10.0.0.1", 80
    final = bytearray()
    final = final + bytes([9])
    for c in range(0, 7, +1):
        for r in range(0, 18, +1):
            for l in range(0, 3, +1):
                final = final + Display[c][r][l]
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.connect((HOST, PORT))
        sock.send(final)
        received = str(sock.recv(1024), "utf-8")
    return 0

def SendOvers():
    Sending = 0
    for i in range(0, 2, +1):
        for h in range(1, 4, +1):
            Overs[i][h] = int(Overs[i][h])
            if ((Overs[i][h] >= 0) and ((Overs[i][h] <= 255))):
                Sending = 0
            else:
                return -1
    for i in range(0, 2, +1):
        if (((ord(Overs[i][0]) >= 65) and (ord(Overs[i][0]) <= 90)) or (
                (ord(Overs[i][0]) >= 48) and (ord(Overs[i][0]) <= 57)) or (ord(Overs[i][0]) == 32) or (
                ord(Overs[i][0]) == 46) or (ord(Overs[i][0]) == 44)):
            Sending = 0
        else:
            return -1

    ResetDisplay()
    setDisplay(Overs[0][0], 0, Overs[0][1], Overs[0][2], Overs[0][3])
    setDisplay(Overs[1][0], 6, Overs[1][1], Overs[1][2], Overs[1][3])
    HOST, PORT = "10.0.0.1", 80
    final = bytearray()
    final = final + bytes([6])
    for c in range(0, 7, +1):
        for r in range(0, 11, +1):
            for l in range(0, 3, +1):
                final = final + Display[c][r][l]
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.connect((HOST, PORT))
        sock.send(final)
        received = str(sock.recv(1024), "utf-8")
    return 0

def SendWickets():
    Sending = 0
    for i in range(0, 2, +1):
        for h in range(1, 4, +1):
            Wickets[i][h] = int(Wickets[i][h])
            if ((Wickets[i][h] >= 0) and ((Wickets[i][h] <= 255))):
                Sending = 0
            else:
                return -1
    for i in range(0, 2, +1):
        if (((ord(Wickets[i][0]) >= 65) and (ord(Wickets[i][0]) <= 90)) or ((ord(Wickets[i][0]) >= 48) and (ord(Wickets[i][0]) <= 57)) or (ord(Wickets[i][0]) == 32) or (ord(Wickets[i][0]) == 46) or (ord(Wickets[i][0]) == 44)):
            Sending = 0
        else:
            return -1

    ResetDisplay()
    setDisplay(Wickets[0][0], 0, Wickets[0][1], Wickets[0][2], Wickets[0][3])
    setDisplay(Wickets[1][0], 6, Wickets[1][1], Wickets[1][2], Wickets[1][3])
    HOST, PORT = "10.0.0.1", 80
    final = bytearray()
    final = final + bytes([8])
    for c in range(0, 7, +1):
        for r in range(0, 11, +1):
            for l in range(0, 3, +1):
                final = final + Display[c][r][l]
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.connect((HOST, PORT))
        sock.send(final)
        received = str(sock.recv(1024), "utf-8")
    return 0

def SendAd():
    HOST, PORT = "10.0.0.1", 80
    final = bytearray()
    adspeed = int(Ad[21][0])
    final = final + bytes([17])
    final = final + bytes([adspeed])
    final = final + bytes([16])
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.connect((HOST, PORT))
        sock.send(final)
        received = str(sock.recv(1024), "utf-8")

    Sending = 0
    for i in range(0, 21, +1):
        for h in range(1, 4, +1):
            Ad[i][h] = int(Ad[i][h])
            if ((Ad[i][h] >= 0) and ((Ad[i][h] <= 255))):
                Sending = 0
            else:
                return -1
    for i in range(0, 21, +1):
        if (((ord(Ad[i][0]) >= 65) and (ord(Ad[i][0]) <= 90)) or (
                (ord(Ad[i][0]) >= 48) and (ord(Ad[i][0]) <= 57)) or (ord(Ad[i][0]) == 32) or (
                ord(Ad[i][0]) == 46) or (ord(Ad[i][0]) == 44)):
            Sending = 0
        else:
            return -1

    ResetDisplay()
    setDisplay(Ad[0][0], 0, Ad[0][1], Ad[0][2], Ad[0][3])
    setDisplay(Ad[1][0], 6, Ad[1][1], Ad[1][2], Ad[1][3])
    setDisplay(Ad[2][0], 12, Ad[2][1], Ad[2][2], Ad[2][3])
    HOST, PORT = "10.0.0.1", 80
    final = bytearray()
    final = final + bytes([10])
    for c in range(0, 7, +1):
        for r in range(0, 18, +1):
            for l in range(0, 3, +1):
                final = final + Display[c][r][l]
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.connect((HOST, PORT))
        sock.send(final)
        received = str(sock.recv(1024), "utf-8")

    ResetDisplay()
    setDisplay(Ad[3][0], 0, Ad[3][1], Ad[3][2], Ad[3][3])
    setDisplay(Ad[4][0], 6, Ad[4][1], Ad[4][2], Ad[4][3])
    setDisplay(Ad[5][0], 12, Ad[5][1], Ad[5][2], Ad[5][3])
    HOST, PORT = "10.0.0.1", 80
    final = bytearray()
    final = final + bytes([11])
    for c in range(0, 7, +1):
        for r in range(0, 18, +1):
            for l in range(0, 3, +1):
                final = final + Display[c][r][l]
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.connect((HOST, PORT))
        sock.send(final)
        received = str(sock.recv(1024), "utf-8")

    ResetDisplay()
    setDisplay(Ad[6][0], 0, Ad[6][1], Ad[6][2], Ad[6][3])
    setDisplay(Ad[7][0], 6, Ad[7][1], Ad[7][2], Ad[7][3])
    setDisplay(Ad[8][0], 12, Ad[8][1], Ad[8][2], Ad[8][3])
    HOST, PORT = "10.0.0.1", 80
    final = bytearray()
    final = final + bytes([12])
    for c in range(0, 7, +1):
        for r in range(0, 18, +1):
            for l in range(0, 3, +1):
                final = final + Display[c][r][l]
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.connect((HOST, PORT))
        sock.send(final)
        received = str(sock.recv(1024), "utf-8")

    ResetDisplay()
    setDisplay(Ad[9][0], 0, Ad[9][1], Ad[9][2], Ad[9][3])
    setDisplay(Ad[10][0], 6, Ad[10][1], Ad[10][2], Ad[10][3])
    setDisplay(Ad[11][0], 12, Ad[11][1], Ad[11][2], Ad[11][3])
    HOST, PORT = "10.0.0.1", 80
    final = bytearray()
    final = final + bytes([13])
    for c in range(0, 7, +1):
        for r in range(0, 18, +1):
            for l in range(0, 3, +1):
                final = final + Display[c][r][l]
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.connect((HOST, PORT))
        sock.send(final)
        received = str(sock.recv(1024), "utf-8")

    ResetDisplay()
    setDisplay(Ad[12][0], 0, Ad[12][1], Ad[12][2], Ad[12][3])
    setDisplay(Ad[13][0], 6, Ad[13][1], Ad[13][2], Ad[13][3])
    setDisplay(Ad[14][0], 12, Ad[14][1], Ad[14][2], Ad[14][3])
    HOST, PORT = "10.0.0.1", 80
    final = bytearray()
    final = final + bytes([14])
    for c in range(0, 7, +1):
        for r in range(0, 18, +1):
            for l in range(0, 3, +1):
                final = final + Display[c][r][l]
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.connect((HOST, PORT))
        sock.send(final)
        received = str(sock.recv(1024), "utf-8")

    ResetDisplay()
    setDisplay(Ad[15][0], 0, Ad[15][1], Ad[15][2], Ad[15][3])
    setDisplay(Ad[16][0], 6, Ad[16][1], Ad[16][2], Ad[16][3])
    setDisplay(Ad[17][0], 12, Ad[17][1], Ad[17][2], Ad[17][3])
    HOST, PORT = "10.0.0.1", 80
    final = bytearray()
    final = final + bytes([15])
    for c in range(0, 7, +1):
        for r in range(0, 18, +1):
            for l in range(0, 3, +1):
                final = final + Display[c][r][l]
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.connect((HOST, PORT))
        sock.send(final)
        received = str(sock.recv(1024), "utf-8")

    ResetDisplay()
    setDisplay(Ad[18][0], 0, Ad[18][1], Ad[18][2], Ad[18][3])
    setDisplay(Ad[19][0], 6, Ad[19][1], Ad[19][2], Ad[19][3])
    setDisplay(Ad[20][0], 12, Ad[20][1], Ad[20][2], Ad[20][3])
    HOST, PORT = "10.0.0.1", 80
    final = bytearray()
    final = final + bytes([16])
    for c in range(0, 7, +1):
        for r in range(0, 18, +1):
            for l in range(0, 3, +1):
                final = final + Display[c][r][l]
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.connect((HOST, PORT))
        sock.send(final)
        received = str(sock.recv(1024), "utf-8")

    return 0

BattingName[0][0] = 'T'
BattingName[0][1] = 0
BattingName[0][2] = 0
BattingName[0][3] = 255
BattingName[1][0] = 'H'
BattingName[1][1] = 105
BattingName[1][2] = 105
BattingName[1][3] = 105
BattingName[2][0] = 'O'
BattingName[2][1] = 0
BattingName[2][2] = 0
BattingName[2][3] = 255
BattingName[3][0] = 'M'
BattingName[3][1] = 105
BattingName[3][2] = 105
BattingName[3][3] = 105
BattingName[4][0] = 'I'
BattingName[4][1] = 0
BattingName[4][2] = 0
BattingName[4][3] = 255
BattingName[5][0] = 'A'
BattingName[5][1] = 105
BattingName[5][2] = 105
BattingName[5][3] = 105
BattingName[6][0] = 'N'
BattingName[6][1] = 0
BattingName[6][2] = 0
BattingName[6][3] = 255
BattingName[7][0] = 'S'
BattingName[7][1] = 105
BattingName[7][2] = 105
BattingName[7][3] = 105

BowlingName[0][0] = 'R'
BowlingName[0][1] = 0
BowlingName[0][2] = 0
BowlingName[0][3] = 255
BowlingName[1][0] = 'O'
BowlingName[1][1] = 255
BowlingName[1][2] = 255
BowlingName[1][3] = 0
BowlingName[2][0] = 'Y'
BowlingName[2][1] = 0
BowlingName[2][2] = 0
BowlingName[2][3] = 255
BowlingName[3][0] = 'A'
BowlingName[3][1] = 255
BowlingName[3][2] = 255
BowlingName[3][3] = 0
BowlingName[4][0] = 'L'
BowlingName[4][1] = 0
BowlingName[4][2] = 0
BowlingName[4][3] = 255
BowlingName[5][0] = ' '
BowlingName[5][1] = 255
BowlingName[5][2] = 255
BowlingName[5][3] = 0
BowlingName[6][0] = ' '
BowlingName[6][1] = 0
BowlingName[6][2] = 0
BowlingName[6][3] = 255
BowlingName[7][0] = ' '
BowlingName[7][1] = 255
BowlingName[7][2] = 255
BowlingName[7][3] = 0

BattingScore[0][0] = '1'
BattingScore[0][1] = 255
BattingScore[0][2] = 255
BattingScore[0][3] = 255
BattingScore[1][0] = '0'
BattingScore[1][1] = 255
BattingScore[1][2] = 255
BattingScore[1][3] = 255
BattingScore[2][0] = '3'
BattingScore[2][1] = 255
BattingScore[2][2] = 255
BattingScore[2][3] = 255

BowlingScore[0][0] = '9'
BowlingScore[0][1] = 255
BowlingScore[0][2] = 255
BowlingScore[0][3] = 255
BowlingScore[1][0] = '9'
BowlingScore[1][1] = 255
BowlingScore[1][2] = 255
BowlingScore[1][3] = 255
BowlingScore[2][0] = '7'
BowlingScore[2][1] = 255
BowlingScore[2][2] = 255
BowlingScore[2][3] = 255

Overs[0][0] = '4'
Overs[0][1] = 255
Overs[0][2] = 255
Overs[0][3] = 255
Overs[1][0] = '9'
Overs[1][1] = 255
Overs[1][2] = 255
Overs[1][3] = 255

Wickets[0][0] = '2'
Wickets[0][1] = 255
Wickets[0][2] = 255
Wickets[0][3] = 255
Wickets[1][0] = '9'
Wickets[1][1] = 255
Wickets[1][2] = 255
Wickets[1][3] = 255

Ad[0][0] = 'B'
Ad[0][1] = 0
Ad[0][2] = 255
Ad[0][3] = 255
Ad[1][0] = 'Y'
Ad[1][1] = 0
Ad[1][2] = 255
Ad[1][3] = 255
Ad[2][0] = ' '
Ad[2][1] = 0
Ad[2][2] = 255
Ad[2][3] = 255
Ad[3][0] = 'M'
Ad[3][1] = 0
Ad[3][2] = 255
Ad[3][3] = 255
Ad[4][0] = 'I'
Ad[4][1] = 0
Ad[4][2] = 255
Ad[4][3] = 255
Ad[5][0] = 'N'
Ad[5][1] = 0
Ad[5][2] = 255
Ad[5][3] = 255
Ad[6][0] = 'D'
Ad[6][1] = 0
Ad[6][2] = 255
Ad[6][3] = 255
Ad[7][0] = 'I'
Ad[7][1] = 0
Ad[7][2] = 255
Ad[7][3] = 255
Ad[8][0] = 'Y'
Ad[8][1] = 0
Ad[8][2] = 255
Ad[8][3] = 255
Ad[9][0] = 'A'
Ad[9][1] = 0
Ad[9][2] = 255
Ad[9][3] = 255
Ad[10][0] = 'C'
Ad[10][1] = 0
Ad[10][2] = 255
Ad[10][3] = 255
Ad[11][0] = 'R'
Ad[11][1] = 0
Ad[11][2] = 255
Ad[11][3] = 255
Ad[12][0] = 'E'
Ad[12][1] = 0
Ad[12][2] = 255
Ad[12][3] = 255
Ad[13][0] = 'A'
Ad[13][1] = 0
Ad[13][2] = 255
Ad[13][3] = 255
Ad[14][0] = 'T'
Ad[14][1] = 0
Ad[14][2] = 255
Ad[14][3] = 255
Ad[15][0] = 'I'
Ad[15][1] = 0
Ad[15][2] = 255
Ad[15][3] = 255
Ad[16][0] = 'O'
Ad[16][1] = 0
Ad[16][2] = 255
Ad[16][3] = 255
Ad[17][0] = 'N'
Ad[17][1] = 0
Ad[17][2] = 255
Ad[17][3] = 255
Ad[18][0] = 'S'
Ad[18][1] = 0
Ad[18][2] = 255
Ad[18][3] = 255
Ad[19][0] = '.'
Ad[19][1] = 0
Ad[19][2] = 255
Ad[19][3] = 255
Ad[20][0] = ' '
Ad[20][1] = 0
Ad[20][2] = 255
Ad[20][3] = 255
Ad[21][0] = 230#Speed 248 - 50

print(SendBattingName())
print(SendBowlingName())
print(SendBattingScore())
print(SendBowlingScore())
print(SendOvers())
print(SendWickets())
print(SendAd())