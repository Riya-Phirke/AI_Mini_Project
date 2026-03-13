import pygame
import chess
from ai import best_move
from config import *

pygame.init()

screen = pygame.display.set_mode((WIDTH, HEIGHT+80))
pygame.display.set_caption("Chess AI")

board = chess.Board()

FONT = pygame.font.SysFont("arial", 28)

# Load images
pieces = {}
piece_names = [
"wp","wr","wn","wb","wq","wk",
"bp","br","bn","bb","bq","bk"
]

for name in piece_names:
    image = pygame.image.load("images/" + name + ".png")
    pieces[name] = pygame.transform.scale(image,(SQUARE_SIZE,SQUARE_SIZE))


selected_square = None


def draw_board():

    colors = [(240,217,181),(181,136,99)]

    for row in range(8):
        for col in range(8):

            color = colors[(row+col)%2]

            pygame.draw.rect(
                screen,
                color,
                (col*SQUARE_SIZE,row*SQUARE_SIZE,SQUARE_SIZE,SQUARE_SIZE)
            )


def draw_pieces():

    for square in chess.SQUARES:

        piece = board.piece_at(square)

        if piece:

            col = chess.square_file(square)
            row = 7 - chess.square_rank(square)

            symbol = piece.symbol()

            if symbol.isupper():
                key = "w" + symbol.lower()
            else:
                key = "b" + symbol

            screen.blit(pieces[key],(col*SQUARE_SIZE,row*SQUARE_SIZE))


def highlight_selected():

    if selected_square is None:
        return

    col = chess.square_file(selected_square)
    row = 7 - chess.square_rank(selected_square)

    pygame.draw.rect(
        screen,
        (0,255,0),
        (col*SQUARE_SIZE,row*SQUARE_SIZE,SQUARE_SIZE,SQUARE_SIZE),
        4
    )


def highlight_moves():

    if selected_square is None:
        return

    for move in board.legal_moves:

        if move.from_square == selected_square:

            col = chess.square_file(move.to_square)
            row = 7 - chess.square_rank(move.to_square)

            pygame.draw.circle(
                screen,
                (0,200,0),
                (
                    col*SQUARE_SIZE + SQUARE_SIZE//2,
                    row*SQUARE_SIZE + SQUARE_SIZE//2
                ),
                10
            )


def draw_status():

    text = ""

    if board.is_checkmate():

        if board.turn == chess.WHITE:
            text = "CHECKMATE - Black Wins"
        else:
            text = "CHECKMATE - White Wins"

    elif board.is_check():
        text = "CHECK"

    text_surface = FONT.render(text,True,(0,0,0))
    screen.blit(text_surface,(10,650))


def draw_restart_button():

    pygame.draw.rect(screen,(200,0,0),(500,650,120,40))

    text = FONT.render("Restart",True,(255,255,255))
    screen.blit(text,(510,655))


running = True

while running:

    draw_board()
    highlight_selected()
    highlight_moves()
    draw_pieces()
    draw_status()
    draw_restart_button()

    pygame.display.update()

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:

            x,y = pygame.mouse.get_pos()

            # Restart button
            if 500 < x < 620 and 650 < y < 690:

                board.reset()
                selected_square = None
                continue

            if y > 640:
                continue

            col = x // SQUARE_SIZE
            row = y // SQUARE_SIZE

            square = chess.square(col,7-row)

            if selected_square is None:

                piece = board.piece_at(square)

                if piece and piece.color == chess.WHITE:
                    selected_square = square

            else:

                move = chess.Move(selected_square,square)

                if move in board.legal_moves:

                    board.push(move)

                    if not board.is_game_over():

                        ai_move = best_move(board,3)

                        if ai_move:
                            board.push(ai_move)

                selected_square = None


pygame.quit()