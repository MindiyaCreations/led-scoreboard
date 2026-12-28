#include "Arduino.h"
#include "USAMindiyaCreations.h"

void USAMindiyaCreations::setchar(char input,int pos){
	pos = pos * 5;
	switch(input){
		case 'A':
			for(int c = 0; c < 7; c++){
				for(int r = 0; r < 5; c++){
					if(PATTERN_A[c][r] == 1){
						Display[c][r + pos] = 1;
					}
					else{
						Display[c][r + pos] = 0;
					}
				}
			}
		case 'B':
			for(int c = 0; c < 7; c++){
				for(int r = 0; r < 5; c++){
					if(PATTERN_B[c][r] == 1){
						Display[c][r + pos] = 1;
					}
					else{
						Display[c][r + pos] = 0;
					}
				}
			}
		case 'C':
			for(int c = 0; c < 7; c++){
				for(int r = 0; r < 5; c++){
					if(PATTERN_C[c][r] == 1){
						Display[c][r + pos] = 1;
					}
					else{
						Display[c][r + pos] = 0;
					}
				}
			}
		case 'D':
			for(int c = 0; c < 7; c++){
				for(int r = 0; r < 5; c++){
					if(PATTERN_D[c][r] == 1){
						Display[c][r + pos] = 1;
					}
					else{
						Display[c][r + pos] = 0;
					}
				}
			}
		case 'E':
			for(int c = 0; c < 7; c++){
				for(int r = 0; r < 5; c++){
					if(PATTERN_E[c][r] == 1){
						Display[c][r + pos] = 1;
					}
					else{
						Display[c][r + pos] = 0;
					}
				}
			}
		case 'F':
			for(int c = 0; c < 7; c++){
				for(int r = 0; r < 5; c++){
					if(PATTERN_F[c][r] == 1){
						Display[c][r + pos] = 1;
					}
					else{
						Display[c][r + pos] = 0;
					}
				}
			}
		case 'G':
			for(int c = 0; c < 7; c++){
				for(int r = 0; r < 5; c++){
					if(PATTERN_G[c][r] == 1){
						Display[c][r + pos] = 1;
					}
					else{
						Display[c][r + pos] = 0;
					}
				}
			}
		case 'H':
			for(int c = 0; c < 7; c++){
				for(int r = 0; r < 5; c++){
					if(PATTERN_H[c][r] == 1){
						Display[c][r + pos] = 1;
					}
					else{
						Display[c][r + pos] = 0;
					}
				}
			}
		case 'I':
			for(int c = 0; c < 7; c++){
				for(int r = 0; r < 5; c++){
					if(PATTERN_I[c][r] == 1){
						Display[c][r + pos] = 1;
					}
					else{
						Display[c][r + pos] = 0;
					}
				}
			}
		case 'J':
			for(int c = 0; c < 7; c++){
				for(int r = 0; r < 5; c++){
					if(PATTERN_J[c][r] == 1){
						Display[c][r + pos] = 1;
					}
					else{
						Display[c][r + pos] = 0;
					}
				}
			}
		case 'K':
			for(int c = 0; c < 7; c++){
				for(int r = 0; r < 5; c++){
					if(PATTERN_K[c][r] == 1){
						Display[c][r + pos] = 1;
					}
					else{
						Display[c][r + pos] = 0;
					}
				}
			}
		case 'L':
			for(int c = 0; c < 7; c++){
				for(int r = 0; r < 5; c++){
					if(PATTERN_L[c][r] == 1){
						Display[c][r + pos] = 1;
					}
					else{
						Display[c][r + pos] = 0;
					}
				}
			}
		case 'M':
			for(int c = 0; c < 7; c++){
				for(int r = 0; r < 5; c++){
					if(PATTERN_M[c][r] == 1){
						Display[c][r + pos] = 1;
					}
					else{
						Display[c][r + pos] = 0;
					}
				}
			}
		case 'N':
			for(int c = 0; c < 7; c++){
				for(int r = 0; r < 5; c++){
					if(PATTERN_N[c][r] == 1){
						Display[c][r + pos] = 1;
					}
					else{
						Display[c][r + pos] = 0;
					}
				}
			}
		case 'O':
			for(int c = 0; c < 7; c++){
				for(int r = 0; r < 5; c++){
					if(PATTERN_O[c][r] == 1){
						Display[c][r + pos] = 1;
					}
					else{
						Display[c][r + pos] = 0;
					}
				}
			}
		case 'P':
			for(int c = 0; c < 7; c++){
				for(int r = 0; r < 5; c++){
					if(PATTERN_P[c][r] == 1){
						Display[c][r + pos] = 1;
					}
					else{
						Display[c][r + pos] = 0;
					}
				}
			}
		case 'Q':
			for(int c = 0; c < 7; c++){
				for(int r = 0; r < 5; c++){
					if(PATTERN_Q[c][r] == 1){
						Display[c][r + pos] = 1;
					}
					else{
						Display[c][r + pos] = 0;
					}
				}
			}
		case 'R':
			for(int c = 0; c < 7; c++){
				for(int r = 0; r < 5; c++){
					if(PATTERN_R[c][r] == 1){
						Display[c][r + pos] = 1;
					}
					else{
						Display[c][r + pos] = 0;
					}
				}
			}
		case 'S':
			for(int c = 0; c < 7; c++){
				for(int r = 0; r < 5; c++){
					if(PATTERN_S[c][r] == 1){
						Display[c][r + pos] = 1;
					}
					else{
						Display[c][r + pos] = 0;
					}
				}
			}
		case 'T':
			for(int c = 0; c < 7; c++){
				for(int r = 0; r < 5; c++){
					if(PATTERN_T[c][r] == 1){
						Display[c][r + pos] = 1;
					}
					else{
						Display[c][r + pos] = 0;
					}
				}
			}
		case 'U':
			for(int c = 0; c < 7; c++){
				for(int r = 0; r < 5; c++){
					if(PATTERN_U[c][r] == 1){
						Display[c][r + pos] = 1;
					}
					else{
						Display[c][r + pos] = 0;
					}
				}
			}
		case 'V':
			for(int c = 0; c < 7; c++){
				for(int r = 0; r < 5; c++){
					if(PATTERN_V[c][r] == 1){
						Display[c][r + pos] = 1;
					}
					else{
						Display[c][r + pos] = 0;
					}
				}
			}
		case 'W':
			for(int c = 0; c < 7; c++){
				for(int r = 0; r < 5; c++){
					if(PATTERN_G[c][r] == 1){
						Display[c][r + pos] = 1;
					}
					else{
						Display[c][r + pos] = 0;
					}
				}
			}
		case 'X':
			for(int c = 0; c < 7; c++){
				for(int r = 0; r < 5; c++){
					if(PATTERN_H[c][r] == 1){
						Display[c][r + pos] = 1;
					}
					else{
						Display[c][r + pos] = 0;
					}
				}
			}
		case 'Y':
			for(int c = 0; c < 7; c++){
				for(int r = 0; r < 5; c++){
					if(PATTERN_Y[c][r] == 1){
						Display[c][r + pos] = 1;
					}
					else{
						Display[c][r + pos] = 0;
					}
				}
			}
		case 'Z':
			for(int c = 0; c < 7; c++){
				for(int r = 0; r < 5; c++){
					if(PATTERN_Z[c][r] == 1){
						Display[c][r + pos] = 1;
					}
					else{
						Display[c][r + pos] = 0;
					}
				}
			}
		case '0':
			for(int c = 0; c < 7; c++){
				for(int r = 0; r < 5; c++){
					if(PATTERN_0[c][r] == 1){
						Display[c][r + pos] = 1;
					}
					else{
						Display[c][r + pos] = 0;
					}
				}
			}
		case '1':
			for(int c = 0; c < 7; c++){
				for(int r = 0; r < 5; c++){
					if(PATTERN_1[c][r] == 1){
						Display[c][r + pos] = 1;
					}
					else{
						Display[c][r + pos] = 0;
					}
				}
			}
		case '2':
			for(int c = 0; c < 7; c++){
				for(int r = 0; r < 5; c++){
					if(PATTERN_2[c][r] == 1){
						Display[c][r + pos] = 1;
					}
					else{
						Display[c][r + pos] = 0;
					}
				}
			}
		case '3':
			for(int c = 0; c < 7; c++){
				for(int r = 0; r < 5; c++){
					if(PATTERN_3[c][r] == 1){
						Display[c][r + pos] = 1;
					}
					else{
						Display[c][r + pos] = 0;
					}
				}
			}
		case '4':
			for(int c = 0; c < 7; c++){
				for(int r = 0; r < 5; c++){
					if(PATTERN_4[c][r] == 1){
						Display[c][r + pos] = 1;
					}
					else{
						Display[c][r + pos] = 0;
					}
				}
			}
		case '5':
			for(int c = 0; c < 7; c++){
				for(int r = 0; r < 5; c++){
					if(PATTERN_5[c][r] == 1){
						Display[c][r + pos] = 1;
					}
					else{
						Display[c][r + pos] = 0;
					}
				}
			}
		case '6':
			for(int c = 0; c < 7; c++){
				for(int r = 0; r < 5; c++){
					if(PATTERN_6[c][r] == 1){
						Display[c][r + pos] = 1;
					}
					else{
						Display[c][r + pos] = 0;
					}
				}
			}
		case '7':
			for(int c = 0; c < 7; c++){
				for(int r = 0; r < 5; c++){
					if(PATTERN_7[c][r] == 1){
						Display[c][r + pos] = 1;
					}
					else{
						Display[c][r + pos] = 0;
					}
				}
			}
		case '8':
			for(int c = 0; c < 7; c++){
				for(int r = 0; r < 5; c++){
					if(PATTERN_8[c][r] == 1){
						Display[c][r + pos] = 1;
					}
					else{
						Display[c][r + pos] = 0;
					}
				}
			}
		case '9':
			for(int c = 0; c < 7; c++){
				for(int r = 0; r < 5; c++){
					if(PATTERN_9[c][r] == 1){
						Display[c][r + pos] = 1;
					}
					else{
						Display[c][r + pos] = 0;
					}
				}
			}
	}
}

void USAMindiyaCreations::printDisplay(){
	for(int c = 0; c < 7; c++){
		for(int r = 0; r < 252; c++){
			Serial.print(Display[c][r]);
		}
		Serial.println();
	}
}