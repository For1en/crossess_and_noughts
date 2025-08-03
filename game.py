#!./myenv/bin/python3

import pygame, time

#screen size
WIDTH = 300
HEIGHT = 300

#main initialization
pygame.init()
pygame.font.init()
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 100)
# set screen size
screen = pygame.display.set_mode((WIDTH, HEIGHT))
#set screen caption
pygame.display.set_caption('crosses and noughts')

#draw the playing field
def draw_field():
    #vertical lines
    pygame.draw.line(screen, "black", (100, 0), (100, 300), 5)
    pygame.draw.line(screen, "black", (200, 0), (200, 300), 5)

    #horizontal lines
    pygame.draw.line(screen, "black", (0, 100), (300, 100), 5)
    pygame.draw.line(screen, "black", (0, 200), (300, 200), 5) 

#draw playing board 
def set_board():
    return [[None for _ in range(3)] for _ in range(3)]

#reset the game
def reset_game():
    global board, current_player
    
    board = set_board()
    pygame.display.set_caption('crosses and noughts')
    current_player = 'X'

#
def play(row, col):
    global current_player

    if board[row][col] is None:
        text = font.render(current_player, True, 'black')
        text_rect = text.get_rect(center=(col * 100 + 50, row * 100 + 50))
        board[row][col] = (current_player, text, text_rect)
        current_player = "O" if current_player == "X" else "X"

#draw the board 
def draw_board():
    for col in board:
        for row in col:
            if row:
                screen.blit(row[1], row[2])

#check if someones won
def if_winner():
    global board
    global current_player

    lines = []

    # horizontal
    for row in board:
        lines.append([cell[0] if cell else None for cell in row])

    # vertical
    for col in range(3):
        lines.append([board[row][col][0] if board[row][col] else None for row in range(3)])

    # left to right
    lines.append([board[i][i][0] if board[i][i] else None for i in range(3)])

    # right to left
    lines.append([board[i][2 - i][0] if board[i][2 - i] else None for i in range(3)])

    for line in lines:
        if line[0] and line[0] == line[1] == line[2]:
            pygame.display.set_caption(f'{line[0]} is the winner')
            time.sleep(2)
            reset_game()
            return
        

#check if the board is filled
def if_filled():
    global board
    global current_player

    for i in board:
        for j in i:
            if j is None:
                return False
            
    pygame.display.set_caption('Draw')
    time.sleep(2)
    reset_game()

#playing cycle
running = True 
current_player = 'X'
board = set_board()

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONUP:
            mouseX, mouseY = pygame.mouse.get_pos()
            row = mouseY // 100
            col = mouseX // 100

            play(row, col)
            
    screen.fill('white')
    draw_field()
    draw_board()
    pygame.display.update()
    if_winner()
    if_filled()
    
    clock.tick(60)

pygame.quit()