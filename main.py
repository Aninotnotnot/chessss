import pygame
import sys

pygame.init()

WIDTH, HEIGHT = 640, 640
ROWS, COLS = 8, 8
SQUARE = WIDTH // COLS

WHITE = (240, 217, 181)
BROWN = (181, 136, 99)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Python Chess")

font = pygame.font.SysFont(None, 60)

# Piece symbols
pieces = {
    "r": "♜", "n": "♞", "b": "♝", "q": "♛", "k": "♚", "p": "♟",
    "R": "♖", "N": "♘", "B": "♗", "Q": "♕", "K": "♔", "P": "♙"
}

# Starting board
board = [
["r","n","b","q","k","b","n","r"],
["p","p","p","p","p","p","p","p"],
["","","","","","","",""],
["","","","","","","",""],
["","","","","","","",""],
["","","","","","","",""],
["P","P","P","P","P","P","P","P"],
["R","N","B","Q","K","B","N","R"]
]

selected = None
turn = "white"

def draw_board():
    for row in range(ROWS):
        for col in range(COLS):
            color = WHITE if (row+col)%2==0 else BROWN
            pygame.draw.rect(screen,color,(col*SQUARE,row*SQUARE,SQUARE,SQUARE))

def draw_pieces():
    for row in range(ROWS):
        for col in range(COLS):
            piece = board[row][col]
            if piece != "":
                text = font.render(pieces[piece], True, (0,0,0))
                screen.blit(text,(col*SQUARE+20,row*SQUARE+10))

def valid_move(piece, start, end):
    sr, sc = start
    er, ec = end

    dr = er - sr
    dc = ec - sc

    piece = piece.lower()

    if piece == "p":
        direction = -1 if board[sr][sc].isupper() else 1
        if dc == 0 and dr == direction and board[er][ec]=="":
            return True
        if abs(dc)==1 and dr == direction and board[er][ec]!="":
            return True

    if piece == "r":
        if sr==er or sc==ec:
            return True

    if piece == "n":
        if (abs(dr),abs(dc)) in [(2,1),(1,2)]:
            return True

    if piece == "b":
        if abs(dr)==abs(dc):
            return True

    if piece == "q":
        if sr==er or sc==ec or abs(dr)==abs(dc):
            return True

    if piece == "k":
        if max(abs(dr),abs(dc))==1:
            return True

    return False

def move_piece(start,end):
    sr,sc = start
    er,ec = end

    piece = board[sr][sc]

    if valid_move(piece,start,end):
        board[er][ec] = piece
        board[sr][sc] = ""
        return True

    return False

running = True

while running:
    screen.fill((0,0,0))
    draw_board()
    draw_pieces()

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.MOUSEBUTTONDOWN:
            x,y = pygame.mouse.get_pos()
            row = y // SQUARE
            col = x // SQUARE

            if selected is None:
                if board[row][col] != "":
                    selected = (row,col)
            else:
                if move_piece(selected,(row,col)):
                    turn = "black" if turn=="white" else "white"
                selected = None

    pygame.display.flip()
