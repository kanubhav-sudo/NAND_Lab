
// ========================================
// NAND2TETRIS CAPSTONE PROJECT
// Name: Anubhav Kashyap
// Roll No: 2501730017
// K = 17
// Box Height = 20 rows
// Box Width = 32 pixels
// Starting Row = 17
// ========================================

(LOOP)

// Check if a keyboard key is pressed
@KBD
D=M

@BLACK
D;JGT

// If no key is pressed, select white
@COLOR
M=0

@DRAW
0;JMP

// If a key is pressed, select black
(BLACK)
@COLOR
M=-1

// Calculate starting screen address
(DRAW)
@SCREEN
D=A

@544
D=D+A

@R14
M=D

// Set number of rows to 20
@20
D=A

@R13
M=D

// Draw the rectangle
(ROWLOOP)

// Get selected colour
@COLOR
D=M

// Draw first 16 pixels
@R14
A=M
M=D

// Move to second word
@R14
M=M+1

// Draw next 16 pixels
@R14
A=M
M=D

// Move to next screen row
@R14
M=M+1

@30
D=A

@R14
M=D+M

// Decrease row counter
@R13
MD=M-1

// Continue until 20 rows are drawn
@ROWLOOP
D;JGT

// Check keyboard again
@LOOP
0;JMP
