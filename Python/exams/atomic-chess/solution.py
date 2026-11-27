FILE_NAME = 'game.txt'
COLUMN_LOOKUP = {'a':'1','b':'2','c':'3','d':'4','e':'5','f':'6','g':'7','h':'8'}
WHITE_PLAYER = 'white'
BLACK_PLAYER = 'black'
PLAYER_LOOKUP = {'+':BLACK_PLAYER,'-':WHITE_PLAYER}
EMPTY = "  "
KING = 'K'
PAWN = 'p'
import sys

#initialization
def get_checkboard(game): #return checkboard as a table ([riga]],[riga2],...)
    checkboard = list()
    for i in range(8):
        checkboard.append(game[i].split(sep='|'))
    checkboard.reverse()
    return checkboard

def get_moves(game): #restituisce una lista di liste a due elementi - [rc di partenza,rc di arrivo]
    unconverted_moves = list()
    for i in range(8,len(game)):
        unconverted_moves.append(game[i])

    moves = convert_moves(unconverted_moves=unconverted_moves)

    return moves 

def convert_moves(unconverted_moves): #convert from letters to all numbers
    moves = list()
    for move in unconverted_moves:
        line = ''
        for char in move:
            if char.isalpha():
                line += COLUMN_LOOKUP[char]
            else:
                line += char
        moves.append(line.split('-'))
    
    return moves

def get_game(): #return tuple checkboard,moves
    try:
        with open(FILE_NAME) as game_file:
            game = game_file.read().splitlines()
            checkboard = get_checkboard(game=game)
            moves = get_moves(game=game)
            return checkboard,moves
    except OSError:
        print("Yeuch!")
        sys.exit()

#runtime vero
def print_checkboard(checkboard):
    print('-----------------------------------------')
    for row in reversed(checkboard):
        line = ""
        for column in row:
            line += "| " + column + " "
        print(line + "|")
        print('-----------------------------------------')
    print()

def update_checkboard(checkboard,move,player):

    win_condition = False
    starting_column = int(move[0][0])-1 #[['32', '34'], ['37', '35'], ['22', '24']]
    starting_row = int(move[0][1])-1
    #salvo la pedina dalla partenza
    piece = checkboard[starting_row][starting_column]

    # arrivo
    destination_column = int(move[1][0])-1
    destination_row = int(move[1][1])-1
    destination_piece = checkboard[destination_row][destination_column]

    move_is_valid = is_move_valid(starting_piece=piece,player=player,destination_piece=destination_piece)
    destination_is_enemy = is_destination_enemy(player=player,destination_piece=destination_piece)

    if move_is_valid and destination_is_enemy: #se la mossa è valida
        print("Boom!") 
        checkboard[starting_row][starting_column] = EMPTY
        win_condition = explosion_checkboard(checkboard=checkboard,row=destination_row,column=destination_column)
    elif move_is_valid: #sennò
        checkboard[destination_row][destination_column] = piece
        checkboard[starting_row][starting_column] = EMPTY

    return win_condition

def explosion_checkboard(checkboard, row, column):
    exploded_kings = set()
    for r in range(max(0, row - 1), min(8, row + 2)):
        for c in range(max(0, column - 1), min(8, column + 2)):
            piece = checkboard[r][c]
            if piece[0] == PAWN and (r, c) != (row, column):
                continue   # i pedoni vicini si salvano
            if piece[0] == KING:
                exploded_kings.add(PLAYER_LOOKUP[piece[1]])
            checkboard[r][c] = EMPTY
    return exploded_kings

#condizioni
def is_move_valid(starting_piece,player,destination_piece):
    starting_is_empty = starting_piece == EMPTY 

    if starting_is_empty:
        print("Mossa invalida perchè la casella di partenza è vuota")
        return False
    
    if destination_piece != EMPTY:
        is_destination_players = PLAYER_LOOKUP[destination_piece[1]] == player
    else:
        is_destination_players = False
    #la partenza è del player e la destinazione non è del player
    is_players_starting_piece = PLAYER_LOOKUP[starting_piece[1]] == player
    if not is_players_starting_piece or is_destination_players:
        print("La mossa è invalida perchè la partenza non è del player o la destinazione è del player ")
        return False

    return True
    
def is_destination_enemy(player,destination_piece):
    if destination_piece != EMPTY:
        destination_player = PLAYER_LOOKUP[destination_piece[1]]
        if destination_player != player:
            return True
        else:
            return False
    
    return False

def main():
    checkboard,moves = get_game() 
    print_checkboard(checkboard=checkboard)
    current_player = WHITE_PLAYER
    for move in moves:

            print(f'\nPlayer {current_player} is moving')
            win_condition = update_checkboard(checkboard,move,current_player) #restituisce win condition e eventuale vincitore
            print_checkboard(checkboard)
            if win_condition:
                print(f"PLAYER {current_player.capitalize()} WINS")
                sys.exit()
            elif current_player == BLACK_PLAYER:
                current_player = WHITE_PLAYER
            elif current_player == WHITE_PLAYER:
                current_player = BLACK_PLAYER



        
    







if __name__ == '__main__':
    main()