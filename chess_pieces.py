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

white_pieces = [w_king_axis, wq_axis, wk1_axis, wk2_axis, wb1_axis, wb2_axis, wr1_axis, wr2_axis, wp1_axis, wp2_axis, wp3_axis, wp4_axis, wp5_axis, wp6_axis, wp7_axis, wp8_axis]
black_pieces = [b_king_axis, bq_axis, bk1_axis, bk2_axis, bb1_axis, bb2_axis, br1_axis, br2_axis, bp1_axis, bp2_axis, bp3_axis, bp4_axis, bp5_axis, bp6_axis, bp7_axis, bp8_axis]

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

white_attack_spaces = []
black_attack_spaces = []

class piece:
    def __init__(self,x,y,axis,color):
        global white_attack_spaces, black_attack_spaces
        self.moved = False
        self.color = color
        self.x = x
        self.y = y
        self.axis = (self.x, self.y)
        self.old_axis = self.axis
        self.full_refresh()
        self.attack_spaces = self.list_possible_moves()
        if self.color == "white":
            white_attack_spaces.append(self.attack_spaces)
        elif self.color == "black":
            black_attack_spaces.append(self.attack_spaces)

    def move(self, new_x, new_y):
        global turn
        self.old_axis_string = f"{self.x} {self.y}"
        self.old_axis = (int(self.old_axis_string[0]), int(self.old_axis_string[2]))
        self.x = new_x
        self.y = new_y
        self.axis = (self.x, self.y)
        self.full_refresh()
        set_all_to_move_piece()
        set_all_pieces()
        if turn == "white":
            turn = "black"
        elif turn == "black":
            turn = "white"

    def list_possible_moves(self):
        print("This is a requires list_possible_moves() method")

    def update_axis(self):
        global white_pieces, black_pieces
        if self.color == "white":
            try:
                white_pieces.remove(self.old_axis)
                white_pieces.append(self.axis)
            except ValueError:
                if self.old_axis in white_pieces:
                    print(f"failed to remove axis {self.old_axis} from white_pieces\nvalues in white_pieces: {white_pieces}")
        elif self.color == "black":
            try:
                black_pieces.remove(self.old_axis)
                black_pieces.append(self.axis)
            except ValueError:
                if self.old_axis in black_pieces:
                    print(f"failed to remove axis {self.old_axis} from black_pieces\nvalues in black_pieces: {black_pieces}")

    def update_attack_spaces(self):
        global white_attack_spaces, black_attack_spaces
        if self.color == "white":
            method_list = self.list_possible_moves(old=True)
            try:
                white_attack_spaces.remove(method_list)
                white_attack_spaces.append(self.list_possible_moves())
            except ValueError:
                if method_list in white_attack_spaces:
                    print(f"failed to remove attack spaces from white_attack_spaces for the piece on {self.old_axis}\nvalues failed to remove: {method_list}\nvalues in white_attack_spaces: {white_attack_spaces}")
        elif self.color == "black":
            method_list = self.list_possible_moves(old=True)
            try:
                black_attack_spaces.remove(method_list)
                black_attack_spaces.append(self.list_possible_moves())
            except ValueError:
                if method_list in black_attack_spaces:
                    print(f"failed to remove attack spaces from black_attack_spaces for the piece on {self.old_axis}\nvalues failed to remove: {method_list}\nvalues in black_attack_spaces: {black_attack_spaces}")
            self.axis = (self.x, self.y)
    
    def full_refresh(self):
        self.update_axis()
        self.update_attack_spaces()
        if self.color == "white":
            self.possible_moves = self.list_possible_moves([white_pieces])
        elif self.color == "black":
            self.possible_moves = self.list_possible_moves([black_pieces])
        return self.possible_moves

class king(piece):
    def __init__(self,x,y,axis,color):
        super(). __init__ (x,y,axis,color)

    def full_refresh(self):
        self.update_axis()
        self.update_attack_spaces()
        if self.color == "white":
            possible_moves = self.list_possible_moves([white_pieces, black_attack_spaces])
        elif self.color == "black":
            possible_moves = self.list_possible_moves([black_pieces, white_attack_spaces])
        return possible_moves

    def list_possible_moves(self, forbidden = [], old=False):
        unlisted_forbidden = []
        moves = []
        if old == False:
            x = self.x
            y = self.y
        else:
            x = int(self.old_axis[0])
            y = int(self.old_axis[1])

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

class queen(piece):
    def __init__(self,x,y,axis,color):
        super(). __init__ (x,y,axis,color)

class rook(piece):
    def __init__(self,x,y,axis,color):
        super(). __init__ (x,y,axis,color)

class bishop(piece):
    def __init__(self,x,y,axis,color):
        super(). __init__ (x,y,axis,color)

class knight(piece):
    def __init__(self,x,y,axis,color):
        super(). __init__ (x,y,axis,color)

    def list_possible_moves(self, forbidden = [], old=False):
        unlisted_forbidden = []
        moves = []
        if old == False:
            x = self.x
            y = self.y
        else:
            x = int(self.old_axis[0])
            y = int(self.old_axis[1])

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

class pawn(piece):
    def __init__(self,x,y,axis,color):
        super(). __init__ (x,y,axis,color)

    def move(self, new_x, new_y):
        global turn
        self.old_axis_string = f"{self.x} {self.y}"
        self.old_axis = (int(self.old_axis_string[0]), int(self.old_axis_string[2]))
        self.x = new_x
        self.y = new_y
        self.axis = (self.x, self.y)
        self.moved = True
        self.full_refresh()
        set_all_to_move_piece()
        set_all_pieces()
        if turn == "white":
            turn = "black"
        elif turn == "black":
            turn = "white"

    def list_possible_moves(self, forbidden = [], old=False):
        unlisted_forbidden = []
        moves = []

        if old == False:
            x = self.x
            y = self.y
        else:
            x = int(self.old_axis[0])
            y = int(self.old_axis[1])

        if self.color == "black":
            moves.append((x, y-1))
            if self.moved == False:
                moves.append((x, y-2))
            if ((x+1, y-1)) in white_pieces:
                moves.append((x+1, y-1))
            if ((x-1, y-1)) in white_pieces:
                moves.append((x-1, y-1))
        elif self.color == "white":
            moves.append((x, y+1))
            if self.moved == False:
                moves.append((x, y+2))
            if ((x+1, y+1)) in black_pieces:
                moves.append((x+1, y+1))
            if ((x-1, y+1)) in black_pieces:
                moves.append((x-1, y+1))
        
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
wp1 = pawn(wp1_x, wp1_y, wp1_axis, "white")
wp2 = pawn(wp2_x, wp2_y, wp2_axis, "white")
wp3 = pawn(wp3_x, wp3_y, wp3_axis, "white")
wp4 = pawn(wp4_x, wp4_y, wp4_axis, "white")
wp5 = pawn(wp5_x, wp5_y, wp5_axis, "white")
wp6 = pawn(wp6_x, wp6_y, wp6_axis, "white")
wp7 = pawn(wp7_x, wp7_y, wp7_axis, "white")
wp8 = pawn(wp8_x, wp8_y, wp8_axis, "white")
bp1 = pawn(bp1_x, bp1_y, bp1_axis, "black")
bp2 = pawn(bp2_x, bp2_y, bp2_axis, "black")
bp3 = pawn(bp3_x, bp3_y, bp3_axis, "black")
bp4 = pawn(bp4_x, bp4_y, bp4_axis, "black")
bp5 = pawn(bp5_x, bp5_y, bp5_axis, "black")
bp6 = pawn(bp6_x, bp6_y, bp6_axis, "black")
bp7 = pawn(bp7_x, bp7_y, bp7_axis, "black")
bp8 = pawn(bp8_x, bp8_y, bp8_axis, "black")

white_pawns_dict = {
    0: wp1,
    1: wp2,
    2: wp3,
    3: wp4,
    4: wp5,
    5: wp6,
    6: wp7,
    7: wp8,
}

black_pawns_dict = {
    0: bp1,
    1: bp2,
    2: bp3,
    3: bp4,
    4: bp5,
    5: bp6,
    6: bp7,
    7: bp8,
}

white_pieces = [w_king.axis, wq_axis, wk1.axis, wk2.axis, wb1_axis, wb2_axis, wr1_axis, wr2_axis, wp1.axis, wp2.axis, wp3.axis, wp4.axis, wp5.axis, wp6.axis, wp7.axis, wp8.axis]
black_pieces = [b_king.axis, bq_axis, bk1.axis, bk2.axis, bb1_axis, bb2_axis, br1_axis, br2_axis, bp1.axis, bp2.axis, bp3.axis, bp4.axis, bp5.axis, bp6.axis, bp7.axis, bp8.axis]

white_pawns = [wp1.axis, wp2.axis, wp3.axis, wp4.axis, wp5.axis, wp6.axis, wp7.axis, wp8.axis]
black_pawns = [bp1.axis, bp2.axis, bp3.axis, bp4.axis, bp5.axis, bp6.axis, bp7.axis, bp8.axis]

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
    set_piece(w_king.x,w_king.y,white_king_icon)
    set_piece(b_king.x,b_king.y,black_king_icon)
    set_piece(wq_x,wq_y,white_queen_icon)
    set_piece(bq_x,bq_y,black_queen_icon)
    set_piece(wk1.x,wk1.y,white_knight_icon)
    set_piece(wk2.x,wk2.y,white_knight_icon)
    set_piece(bk1.x,bk1.y,black_knight_icon)
    set_piece(bk2.x,bk2.y,black_knight_icon)
    set_piece(wb1_x,wb1_y,white_bishop_icon)
    set_piece(wb2_x,wb2_y,white_bishop_icon)
    set_piece(bb1_x,bb1_y,black_bishop_icon)
    set_piece(bb2_x,bb2_y,black_bishop_icon)
    set_piece(wr1_x,wr1_y,white_rook_icon)
    set_piece(wr2_x,wr2_y,white_rook_icon)
    set_piece(br1_x,br1_y,black_rook_icon)
    set_piece(br2_x,br2_y,black_rook_icon)
    set_piece(wp1.x,wp1.y,white_pawn_icon)
    set_piece(wp2.x,wp2.y,white_pawn_icon)
    set_piece(wp3.x,wp3.y,white_pawn_icon)
    set_piece(wp4.x,wp4.y,white_pawn_icon)
    set_piece(wp5.x,wp5.y,white_pawn_icon)
    set_piece(wp6.x,wp6.y,white_pawn_icon)
    set_piece(wp7.x,wp7.y,white_pawn_icon)
    set_piece(wp8.x,wp8.y,white_pawn_icon)
    set_piece(bp1.x,bp1.y,black_pawn_icon)
    set_piece(bp2.x,bp2.y,black_pawn_icon)
    set_piece(bp3.x,bp3.y,black_pawn_icon)
    set_piece(bp4.x,bp4.y,black_pawn_icon)
    set_piece(bp5.x,bp5.y,black_pawn_icon)
    set_piece(bp6.x,bp6.y,black_pawn_icon)
    set_piece(bp7.x,bp7.y,black_pawn_icon)
    set_piece(bp8.x,bp8.y,black_pawn_icon)

def refresh_moves():
    w_king.full_refresh()
    b_king.full_refresh()
    wk1.full_refresh()
    wk2.full_refresh()
    bk1.full_refresh()
    bk2.full_refresh()
    wp1.full_refresh()
    wp2.full_refresh()
    wp3.full_refresh()
    wp4.full_refresh()
    wp5.full_refresh()
    wp6.full_refresh()
    wp7.full_refresh()
    wp8.full_refresh()
    bp1.full_refresh()
    bp2.full_refresh()
    bp3.full_refresh()
    bp4.full_refresh()
    bp5.full_refresh()
    bp6.full_refresh()
    bp7.full_refresh()
    bp8.full_refresh()

def refresh_board():
    refresh_moves()
    set_all_pieces()

def move_king(x,y):
    if turn == "white":
        if board[f"{x}{y}"] == board[f"{w_king.x}{w_king.y}"]:
            for i in range(len(w_king.possible_moves)):
                board[f"{w_king.possible_moves[i][0]}{w_king.possible_moves[i][1]}"].config(image=grey_dot, command=partial(w_king.move, w_king.possible_moves[i][0], w_king.possible_moves[i][1]), padding=(34,34))
    elif turn == "black":
        if board[f"{x}{y}"] == board[f"{b_king.x}{b_king.y}"]:
            for i in range(len(b_king.possible_moves)):
                board[f"{b_king.possible_moves[i][0]}{b_king.possible_moves[i][1]}"].config(image=grey_dot, command=partial(b_king.move, b_king.possible_moves[i][0], b_king.possible_moves[i][1]), padding=(34,34))

def move_knight(x,y):
    if turn == "white":
        if board[f"{x}{y}"] == board[f"{wk1.x}{wk1.y}"]: 
            for i in range(len(wk1.possible_moves)):
                board[f"{wk1.possible_moves[i][0]}{wk1.possible_moves[i][1]}"].config(image=grey_dot, command=partial(wk1.move, wk1.possible_moves[i][0], wk1.possible_moves[i][1]), padding=(34, 34))
        elif board[f"{y}{x}"] == board[f"{wk2.y}{wk2.x}"]:
            for i in range(len(wk2.possible_moves)):
                board[f"{wk2.possible_moves[i][0]}{wk2.possible_moves[i][1]}"].config(image=grey_dot, command=partial(wk2.move, wk2.possible_moves[i][0], wk2.possible_moves[i][1]), padding=(34, 34))
    elif turn == "black":
        if board[f"{x}{y}"] == board[f"{bk1.x}{bk1.y}"]: 
            for i in range(len(bk1.possible_moves)):
                board[f"{bk1.possible_moves[i][0]}{bk1.possible_moves[i][1]}"].config(image=grey_dot, command=partial(bk1.move, bk1.possible_moves[i][0], bk1.possible_moves[i][1]), padding=(34, 34))
        if board[f"{x}{y}"] == board[f"{bk2.x}{bk2.y}"]: 
                for i in range(len(bk2.possible_moves)):
                    board[f"{bk2.possible_moves[i][0]}{bk2.possible_moves[i][1]}"].config(image=grey_dot, command=partial(bk2.move, bk2.possible_moves[i][0], bk2.possible_moves[i][1]), padding=(34, 34))

def move_pawn(x,y):
    if turn == "white":
        for i in range(len(white_pawns)):
            if board[f"{x}{y}"] == board[f"{white_pawns_dict[i].x}{white_pawns_dict[i].y}"]:
                clicked_pawn = i
                print(white_pawns_dict[clicked_pawn].possible_moves)
                for e in range(len(white_pawns_dict[clicked_pawn].possible_moves)):
                    board[f"{white_pawns_dict[clicked_pawn].possible_moves[e][0]}{white_pawns_dict[clicked_pawn].possible_moves[e][1]}"].config(image=grey_dot, command=partial(white_pawns_dict[clicked_pawn].move, white_pawns_dict[clicked_pawn].possible_moves[e][0], white_pawns_dict[clicked_pawn].possible_moves[e][1]), padding=(34, 34))
                break
    elif turn == "black":
        for i in range(len(black_pawns)):
            if board[f"{x}{y}"] == board[f"{black_pawns_dict[i].x}{black_pawns_dict[i].y}"]:
                clicked_pawn = i
                for e in range(len(black_pawns_dict[clicked_pawn].possible_moves)):
                    board[f"{black_pawns_dict[clicked_pawn].possible_moves[e][0]}{black_pawns_dict[clicked_pawn].possible_moves[e][1]}"].config(image=grey_dot, command=partial(black_pawns_dict[clicked_pawn].move, black_pawns_dict[clicked_pawn].possible_moves[e][0], black_pawns_dict[clicked_pawn].possible_moves[e][1]), padding=(34, 34))

def move_piece(x,y):
    if boolean == True:
        refresh_board()
        move_king(x,y)
        move_knight(x,y)
        move_pawn(x,y)

def set_all_to_move_piece():
    for i in range(8):
        for e in range(8):
            board[f"{e}{i}"].config(command=partial(move_piece, e,i))

set_all_to_move_piece()
boolean = True

set_all_pieces()

if __name__ == "__main__":
    root.mainloop()