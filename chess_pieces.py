import json
import tkinter as tk
from tkinter import ttk
import colors
from PIL import ImageTk, Image
from functools import partial

def placeholder():
    pass

boolean = False

turn = "white"

board = {}

root = tk.Tk()
root.geometry("1000x1000")

w_king_x = 4
w_king_y = 0
w_king_axis = (w_king_x, w_king_y)

b_king_x = 4
b_king_y = 7
b_king_axis = (b_king_x, b_king_y)

wq_x = 3
wq_y = 0
wq_axis = (wq_x, wq_y)

bq_x = 3
bq_y = 7
bq_axis = (bq_x, bq_y)

wk1_x = 1
wk1_y = 0
wk1_axis = (wk1_x, wk1_y)

wk2_x = 6
wk2_y = 0
wk2_axis = (wk2_x, wk2_y)

bk1_x = 1
bk1_y = 7
bk1_axis = (bk1_x, bk1_y)

bk2_x = 6
bk2_y = 7
bk2_axis = (bk2_x, bk2_y)

wb1_x = 2
wb1_y = 0
wb1_axis = (wb1_x, wb1_y)

wb2_x = 5
wb2_y = 0
wb2_axis = (wb2_x, wb2_y)

bb1_x = 2
bb1_y = 7
bb1_axis = (bb1_x, bb1_y)

bb2_x = 5
bb2_y = 7
bb2_axis = (bb2_x, bb2_y)

wr1_x = 0
wr1_y = 0
wr1_axis = (wr1_x, wr1_y)

wr2_x = 7
wr2_y = 0
wr2_axis = (wr2_x, wr2_y)

br1_x = 0
br1_y = 7
br1_axis = (br1_x, br1_y)

br2_x = 7
br2_y = 7
br2_axis = (br2_x, br2_y)

wp1_x = 0
wp1_y = 1
wp1_axis = (wp1_x, wp1_y)

wp2_x = 1
wp2_y = 1
wp2_axis = (wp2_x, wp2_y)

wp3_x = 2
wp3_y = 1
wp3_axis = (wp3_x, wp3_y)

wp4_x = 3
wp4_y = 1
wp4_axis = (wp4_x, wp4_y)

wp5_x = 4
wp5_y = 1
wp5_axis = (wp5_x, wp5_y)

wp6_x = 5
wp6_y = 1
wp6_axis = (wp6_x, wp6_y)

wp7_x = 6
wp7_y = 1
wp7_axis = (wp7_x, wp7_y)

wp8_x = 7
wp8_y = 1
wp8_axis = (wp8_x, wp8_y)

bp1_x = 0
bp1_y = 6
bp1_axis = (bp1_x, bp1_y)

bp2_x = 1
bp2_y = 6
bp2_axis = (bp2_x, bp2_y)

bp3_x = 2
bp3_y = 6
bp3_axis = (bp3_x, bp3_y)

bp4_x = 3
bp4_y = 6
bp4_axis = (bp4_x, bp4_y)

bp5_x = 4
bp5_y = 6
bp5_axis = (bp5_x, bp5_y)

bp6_x = 5
bp6_y = 6
bp6_axis = (bp6_x, bp6_y)

bp7_x = 6
bp7_y = 6
bp7_axis = (bp7_x, bp7_y)

bp8_x = 7
bp8_y = 6
bp8_axis = (bp8_x, bp8_y)

board_color = {}
c = 0
for x in range(8):
    for i in range(8):
        key = f"{x}{i}"
        if c % 2 == 1:
            board_color[key] = "green"
        else:
            board_color[key] = "white"
        c += 1
    c -= 1

for i in range(8):
    for x in range(8):
        if board_color[f"{x}{i}"] == "white":
            key = f"{x}{i}"
            board[key] = ttk.Button(root, text="", style="white.TButton", command=placeholder())
            board[key].grid(row= 7 - i, column= x)
        else:
            key = f"{x}{i}"
            board[key] = ttk.Button(root, text="", style="green.TButton", command=placeholder())
            board[key].grid(row= 7 - i, column= x)

def set_piece(x,y,image_icon):
    board[f"{x}{y}"].config(image=image_icon, padding=(0,0))

class piece:
    def __init__(self,x,y,axis, color):
        self.color = color
        self.x = x
        self.y = y
        self.axis = f"{self.x} {self.y}"

    def list_possible_moves(self):
        print("This is a requirws method")
        return self.axis

    def update_axis(self):
        global white_pieces, black_pieces
        if self.color == "white":
            try:
                white_pieces.remove(self.axis)
            except ValueError:
                print(f"failed to remove axis {self.axis} from white_pieces")
            self.axis = (self.x, self.y)
            white_pieces.append(self.axis)
        elif self.color == "black":
            try:
                black_pieces.remove(self.axis)
            except ValueError:
                print(f"failed to remove axis {self.axis} from black_pieces")
            self.axis = (self.x, self.y)
            black_pieces.append(self.axis)

    def update_attack_spaces(self):
        global white_attack_spaces, black_attack_spaces
        if self.color == "white":
            try:
                white_attack_spaces.remove(self.list_possible_moves())
            except ValueError:
                print(f"failed to remove attack spaces from white_attack_spaces for the piece on {self.axis}")
            self.axis = (self.x, self.y)
            white_attack_spaces.append(self.list_possible_moves())
        elif self.color == "black":
            try:
                black_attack_spaces.remove(self.list_possible_moves())
            except ValueError:
                print(f"failed to remove attack spaces from black_attack_spaces for the piece on {self.axis}")
            self.axis = (self.x, self.y)
            black_attack_spaces.append(self.list_possible_moves())
    
    def full_refresh(self):
        global white_pieces, black_pieces
        self.update_axis()
        self.update_attack_spaces()
        if self.color == "white":
            possible_moves = self.list_possible_moves([white_pieces])
        elif self.color == "black":
            possible_moves = self.list_possible_moves([black_pieces])
        return possible_moves

class king(piece):
    def __init__(self,x,y,axis, color):
        super(). __init__ (x,y,axis, color)

    def full_refresh(self):
        global white_pieces, black_pieces, white_attack_spaces, black_attack_spaces
        self.update_axis()
        self.update_attack_spaces()
        if self.color == "white":
            possible_moves = self.list_possible_moves([white_pieces, black_attack_spaces])
        elif self.color == "black":
            possible_moves = self.list_possible_moves([black_pieces, white_attack_spaces])
        return possible_moves

    def list_possible_moves(self, forbidden = []):
        unlisted_forbidden = []
        moves = []
        x = int(self.axis[0])
        try:
            y = int(self.axis[2])
        except IndexError:
            y = int(self.axis[1])
        moves.append((int(x)+1, y)) #right
        moves.append((x-1, y)) #left
        moves.append((x-1, y+1)) #up left
        moves.append((x, y+1)) #up middle
        moves.append((x+1, y+1)) #up right
        moves.append((x-1, y-1)) #down left
        moves.append((x, y-1)) #down middle
        moves.append((x+1, y-1)) #down right

        if forbidden != []:
            for i in range(len(forbidden)):
                if isinstance(forbidden[i], list):
                    for x in range(len(forbidden[i])):
                        if isinstance(forbidden[i][x], list):
                            for y in range(len(forbidden[i][x])):
                                unlisted_forbidden.append(forbidden[i][x][y])
                        else:
                            unlisted_forbidden.append(forbidden[i][x])
                else:
                    unlisted_forbidden.append(forbidden[i])

        possible_moves = [move for move in moves if 0 <= move[0] < 8 and 0 <= move[1] < 8 and move not in unlisted_forbidden]
        return possible_moves
    
    def __str__(self):
        return json.dumps({"x": self.x, "y": self.y, "type": "King", "color": self.color})

class knight(piece):
    def __init__(self,x,y,axis, color="white"):
        super(). __init__ (x,y,axis, color)

    def list_possible_moves(self, forbidden = []):
        unlisted_forbidden = []
        moves = []
        x = int(self.axis[0])
        try:
            y = int(self.axis[2])
        except IndexError:
            y = int(self.axis[1])
        moves.append((int(x)-1, y+2))
        moves.append((x+1, y+2))
        moves.append((x-1, y-2))
        moves.append((x+1, y-2))
        moves.append((x+2, y+1))
        moves.append((x+2, y-1))
        moves.append((x-2, y+1))
        moves.append((x-2, y-1))

        if forbidden != []:
            for i in range(len(forbidden)):
                if isinstance(forbidden[i], list):
                    for x in range(len(forbidden[i])):
                        if isinstance(forbidden[i][x], list):
                            for y in range(len(forbidden[i][x])):
                                unlisted_forbidden.append(forbidden[i][x][y])
                        else:
                            unlisted_forbidden.append(forbidden[i][x])
                else:
                    unlisted_forbidden.append(forbidden[i])

        possible_moves = [move for move in moves if 0 <= move[0] < 8 and 0 <= move[1] < 8 and move not in unlisted_forbidden]
        return possible_moves


w_king = king(w_king_x, w_king_y, w_king_axis, "white")
b_king = king(b_king_x, b_king_y, b_king_axis, "black")
wk1 = knight(wk1_x, wk1_y, wk1_axis, "white")
wk2 = knight(wk2_x, wk2_y, wk2_axis, "white")
bk1 = knight(bk1_x, bk1_y, bk1_axis, "black")
bk2 = knight(bk2_x, bk2_y, bk2_axis, "black")

white_pieces = [w_king_axis, wq_axis, wk1_axis, wk2_axis, wb1_axis, wb2_axis, wr1_axis, wr2_axis, wp1_axis, wp2_axis, wp3_axis, wp4_axis, wp5_axis, wp6_axis, wp7_axis, wp8_axis]
black_pieces = [b_king_axis, bq_axis, bk1_axis, bk2_axis, bb1_axis, bb2_axis, br1_axis, br2_axis, bp1_axis, bp2_axis, bp3_axis, bp4_axis, bp5_axis, bp6_axis, bp7_axis, bp8_axis]

w_king_attack_spaces = w_king.list_possible_moves()
b_king_attack_spaces = b_king.list_possible_moves()
wk1_attack_spaces = wk1.list_possible_moves()
wk2_attack_spaces = wk2.list_possible_moves()
bk1_attack_spaces = bk1.list_possible_moves()
bk2_attack_spaces = bk2.list_possible_moves()

white_attack_spaces = [w_king_attack_spaces, wk1_attack_spaces, wk2_attack_spaces]
black_attack_spaces = [b_king_attack_spaces, bk1_attack_spaces, bk2_attack_spaces]

w_king_possible_moves = w_king.list_possible_moves([black_attack_spaces,white_pieces])
b_king_possible_moves = b_king.list_possible_moves([white_attack_spaces,black_pieces])
wk1_possible_moves = wk1.list_possible_moves([white_pieces])
wk2_possible_moves = wk2.list_possible_moves([white_pieces])
bk1_possible_moves = bk1.list_possible_moves([black_pieces])
bk2_possible_moves = bk2.list_possible_moves([black_pieces])

def get_and_resize_image(path, width, height):
    img = Image.open(path)
    resize = img.resize((width, height), Image.Resampling.LANCZOS)
    final_img = ImageTk.PhotoImage(resize)
    return final_img

grey_dot = get_and_resize_image("./images/grey_dot.png", 50, 50)
white_king_icon = get_and_resize_image("./images/white_king.png",120,120)
black_king_icon = get_and_resize_image("./images/black_king.png",120,120)
white_queen_icon = get_and_resize_image("./images/white_queen.png",120,120)
black_queen_icon = get_and_resize_image("./images/black_queen.png",120,120)
white_bishop_icon = get_and_resize_image("./images/white_bishop.png",120,120)
black_bishop_icon = get_and_resize_image("./images/black_bishop.png",120,120)
white_knight_icon = get_and_resize_image("./images/white_knight.png",120,120)
black_knight_icon = get_and_resize_image("./images/black_knight.png",120,120)
white_rook_icon = get_and_resize_image("./images/white_rook.png",120,120)
black_rook_icon = get_and_resize_image("./images/black_rook.png",120,120)
white_pawn_icon = get_and_resize_image("./images/white_pawn.png",120,120)
black_pawn_icon = get_and_resize_image("./images/black_pawn.png",120,120)

def set_all_pieces():
    for i in range(8):
        for e in range(8):
            board[f"{e}{i}"].config(image="", padding=(10,50))
    set_piece(w_king_x,w_king_y,white_king_icon)
    set_piece(b_king_x,b_king_y,black_king_icon)
    set_piece(wq_x,wq_y,white_queen_icon)
    set_piece(bq_x,bq_y,black_queen_icon)
    set_piece(wk1_x,wk1_y,white_knight_icon)
    set_piece(wk2_x,wk2_y,white_knight_icon)
    set_piece(bk1_x,bk1_y,black_knight_icon)
    set_piece(bk2_x,bk2_y,black_knight_icon)
    set_piece(wb1_x,wb1_y,white_bishop_icon)
    set_piece(wb2_x,wb2_y,white_bishop_icon)
    set_piece(bb1_x,bb1_y,black_bishop_icon)
    set_piece(bb2_x,bb2_y,black_bishop_icon)
    set_piece(wr1_x,wr1_y,white_rook_icon)
    set_piece(wr2_x,wr2_y,white_rook_icon)
    set_piece(br1_x,br1_y,black_rook_icon)
    set_piece(br2_x,br2_y,black_rook_icon)
    set_piece(wp1_x,wp1_y,white_pawn_icon)
    set_piece(wp2_x,wp2_y,white_pawn_icon)
    set_piece(wp3_x,wp3_y,white_pawn_icon)
    set_piece(wp4_x,wp4_y,white_pawn_icon)
    set_piece(wp5_x,wp5_y,white_pawn_icon)
    set_piece(wp6_x,wp6_y,white_pawn_icon)
    set_piece(wp7_x,wp7_y,white_pawn_icon)
    set_piece(wp8_x,wp8_y,white_pawn_icon)
    set_piece(bp1_x,bp1_y,black_pawn_icon)
    set_piece(bp2_x,bp2_y,black_pawn_icon)
    set_piece(bp3_x,bp3_y,black_pawn_icon)
    set_piece(bp4_x,bp4_y,black_pawn_icon)
    set_piece(bp5_x,bp5_y,black_pawn_icon)
    set_piece(bp6_x,bp6_y,black_pawn_icon)
    set_piece(bp7_x,bp7_y,black_pawn_icon)
    set_piece(bp8_x,bp8_y,black_pawn_icon)

def w_king_refresh_moves():
    w_king_possible_moves = w_king.full_refresh()
    return w_king_possible_moves

def b_king_refresh_moves():
    b_king_possible_moves = b_king.full_refresh()
    return b_king_possible_moves

def wk1_refresh_moves():
    wk1_possible_moves = wk1.full_refresh()
    return wk1_possible_moves

def wk2_refresh_moves():
    wk2_possible_moves = wk2.full_refresh()
    return wk2_possible_moves

def bk1_refresh_moves():
    bk1_possible_moves = bk1.full_refresh()
    return bk1_possible_moves

def bk2_refresh_moves():
    bk2_possible_moves = bk2.full_refresh()
    return bk2_possible_moves

def refresh_moves():
    w_king_refresh_moves()
    b_king_refresh_moves()
    wk1_refresh_moves()
    wk2_refresh_moves()
    bk1_refresh_moves()
    bk2_refresh_moves()

def refresh_board():
    if board.get(ttk.Button(root, image=grey_dot)):
        set_all_to_move_piece()
    refresh_moves()
    set_all_pieces()
    
def w_king_move(new_x,new_y):
    global w_king_x, w_king_y, turn
    w_king_x = new_x
    w_king_y = new_y
    set_all_to_move_piece()
    set_all_pieces()
    if turn == "white":
        turn = "black"
    else:
        turn = "white"

def b_king_move(new_x,new_y):
    global b_king_x, b_king_y, turn
    b_king_x = new_x
    b_king_y = new_y
    set_all_to_move_piece()
    set_all_pieces()
    if turn == "white":
        turn = "black"
    else:
        turn = "white"

def wk1_move(new_x, new_y):
    global wk1_x, wk1_y, wk1_axis, turn
    wk1_x = new_x
    wk1_y = new_y
    wk1_axis = (wk1_x, wk1_y)
    set_all_to_move_piece()
    set_all_pieces()
    if turn == "white":
        turn = "black"
    else:
        turn = "white"

def wk2_move(new_x, new_y):
    global wk2_x, wk2_y, wk2_axis, turn
    wk2_x = new_x
    wk2_y = new_y
    wk2_axis = (wk2_x, wk2_y)
    set_all_to_move_piece()
    set_all_pieces()
    if turn == "white":
        turn = "black"
    else:
        turn = "white"

def bk1_move(new_x, new_y):
    global bk1_x, bk1_y, bk1_axis, turn
    bk1_x = new_x
    bk1_y = new_y
    bk1_axis = (bk1_x, bk1_y)
    set_all_to_move_piece()
    set_all_pieces()
    if turn == "white":
        turn = "black"
    else:
        turn = "white"

def bk2_move(new_x, new_y):
    global bk2_x, bk2_y, bk2_axis, turn
    bk2_x = new_x
    bk2_y = new_y
    bk2_axis = (bk2_x, bk2_y)
    set_all_to_move_piece()
    set_all_pieces()
    if turn == "white":
        turn = "black"
    else:
        turn = "white"

def move_king(x,y):
    if turn == "white":
        if board[f"{x}{y}"] == board[f"{w_king_x}{w_king_y}"]:
            for i in range(len(w_king_possible_moves)):
                if board_color[f"{w_king_possible_moves[i][0]}{w_king_possible_moves[i][1]}"] == "white":
                    board[f"{w_king_possible_moves[i][0]}{w_king_possible_moves[i][1]}"].config(image=grey_dot, style="white.TButton", command=partial(w_king_move, w_king_possible_moves[i][0], w_king_possible_moves[i][1]), padding=(34,34))
                if board_color[f"{w_king_possible_moves[i][0]}{w_king_possible_moves[i][1]}"] == "green":
                    board[f"{w_king_possible_moves[i][0]}{w_king_possible_moves[i][1]}"].config(image=grey_dot, style="green.TButton", command=partial(w_king_move, w_king_possible_moves[i][0], w_king_possible_moves[i][1]), padding=(34,34))
    elif turn == "black":
        if board[f"{x}{y}"] == board[f"{b_king_x}{b_king_y}"]:
            for i in range(len(b_king_possible_moves)):
                if board_color[f"{b_king_possible_moves[i][0]}{b_king_possible_moves[i][1]}"] == "white":
                    board[f"{b_king_possible_moves[i][0]}{b_king_possible_moves[i][1]}"].config(image=grey_dot, style="white.TButton", command=partial(b_king_move, b_king_possible_moves[i][0], b_king_possible_moves[i][1]), padding=(34,34))
                if board_color[f"{b_king_possible_moves[i][0]}{b_king_possible_moves[i][1]}"] == "green":
                    board[f"{b_king_possible_moves[i][0]}{b_king_possible_moves[i][1]}"].config(image=grey_dot, style="green.TButton", command=partial(b_king_move, b_king_possible_moves[i][0], b_king_possible_moves[i][1]), padding=(34,34))

def move_knight(x,y):
    if turn == "white":
        if board[f"{x}{y}"] == board[f"{wk1_x}{wk1_y}"]: 
            for i in range(len(wk1_possible_moves)):
                board[f"{wk1_possible_moves[i][0]}{wk1_possible_moves[i][1]}"].config(image=grey_dot, command=partial(wk1_move, wk1_possible_moves[i][0], wk1_possible_moves[i][1]), padding=(34, 34))
        elif board[f"{y}{x}"] == board[f"{wk2_y}{wk2_x}"]:
            for i in range(len(wk2_possible_moves)):
                board[f"{wk2_possible_moves[i][0]}{wk2_possible_moves[i][1]}"].config(image=grey_dot, command=partial(wk2_move, wk2_possible_moves[i][0], wk2_possible_moves[i][1]), padding=(34, 34))
    elif turn == "black":
        if board[f"{x}{y}"] == board[f"{bk1_x}{bk1_y}"]: 
            for i in range(len(bk1_possible_moves)):
                board[f"{bk1_possible_moves[i][0]}{bk1_possible_moves[i][1]}"].config(image=grey_dot, command=partial(bk1_move, bk1_possible_moves[i][0], bk1_possible_moves[i][1]), padding=(34, 34))
        if board[f"{x}{y}"] == board[f"{bk2_x}{bk2_y}"]: 
                for i in range(len(bk2_possible_moves)):
                    board[f"{bk2_possible_moves[i][0]}{bk2_possible_moves[i][1]}"].config(image=grey_dot, command=partial(bk2_move, bk2_possible_moves[i][0], bk2_possible_moves[i][1]), padding=(34, 34))

def move_piece(x,y):
    if boolean == True:
        refresh_board()
        move_king(x,y)
        move_knight(x,y)

def set_all_to_move_piece():
    for i in range(8):
        for e in range(8):
            board[f"{e}{i}"].config(command=partial(move_piece, e,i))

set_all_to_move_piece()
boolean = True

set_all_pieces()

if __name__ == "__main__":
    root.mainloop()