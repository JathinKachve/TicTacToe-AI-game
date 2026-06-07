from TicTacToe_AI_player import  HumanPlayer,RandomComputerPlayer,GeniusComputerPlayer

class TicTacToe:
    def __init__(self):
        self.board = [" " for _ in range(9)] #we will use a single list to represents 3x3 board
        self.current_winner = None #keep track of winner!

    def print_board(self):
        #this is just getting the rows 
        for row in [self.board[i*3:(i+1)*3] for i in  range(3)]:
            print(" |"+" |".join(row) + ' |')

    @staticmethod
    def print_board_nums():
        # 0 | 1 | 2 etc (tells us what number corresponds to what box)
        number_board = [[str(i) for i in range(j*3,(j+1)*3)] for j in range(3)]
        for row in number_board:
            print('| ' + " | ".join(row) + " |")
    
    def available_moves(self):
        #return []
        moves = []
        for (i,spot) in enumerate(self.board):
            #['x','x','o'] ==>[(0,'x'),(1,'x'),(2,'x')]
            if spot == " ":
                moves.append(i)
        return moves
        #we can write thiss as below ss well
        #return [i for i,spot in enumerate(sself.board) if spot ==  ' ' ]
    
    def empty_squares(self):
        return " " in self.board

    def num_empty_squares(self):
        return len(self.available_moves())
        #we can also write return self.board.count(' ')

   


    
    def make_move(self,square,letter):
        # if valid move,then make the move (assign square to letter)
        # then return true.if invalid return false
        if self.board[square] == ' ':
            self.board[square] = letter
            if self.winner(square,letter):
                self.current_winner = letter 
            return True 
        return False

    def winner(self,square,letter):
        # winner if 3 in a row anywhere...we have to check all of these!
        # first lets  check the row
        row_ind = square//3
        row  = self.board[row_ind*3 : (row_ind + 1)  * 3]
        if all([spot  == letter for spot  in row]):
            return True 
        
        #check columns
        col_ind = square %3
        column  = [self.board[col_ind+i*3] for i in range(3)]
        if all([spot  == letter for spot  in column]):
            return True   

        #check diagnols
        #but only if the square is an even number(0,2,4,6,8)
        #  these are the only moves possible to win a diagnol

        if square % 2 == 0:
            diagnol1 = [self.board[i] for i in [0,4,8]] #left to right diagnol
            if all([spot  == letter for spot  in diagnol1]):
                return True 
            diagnol2 = [self.board[i] for i in  [2,4,6]] #right to left diagnol
            if all([spot  == letter for spot  in diagnol2]):
                return True 
        #if all of these fail
        return False

    def play(self,x_player,o_player,print_game=True):
        #returns the winner of  the game(the letter)! or None for a tie
        if print_game:
            self.print_board_nums()
            
        letter = 'X' #starting letter 
        #iterate while the game still has empty squares 
        #(we do not have to worry because wee will just return that
        # which breaks the loop)
        while self.empty_squares():
            #get the move from the appropriate player
            if letter == 'O':
                square = o_player.get_move(self)
            else:
                square = x_player.get_move(self)
            # let's define a function to make  a move!
            if self.make_move(square,letter):
                if print_game:
                    print(f'{letter} makes a move to square {square}')
                    self.print_board()
                    print(" ") #just empty line
                if self.current_winner:
                    if print_game:
                        print(letter + ' wins!')
                    return letter    
                    # after we made our move,we need to alternate letters
                letter = 'O' if letter == 'X' else 'X'
                    # if letter == 'X':
                    #     letter = 'O'
                    # else:
                    #     letter = "X"

        if print_game:
            print('It is a Tie!')

if __name__ == '__main__':
    x_player = HumanPlayer('X')
    o_player = GeniusComputerPlayer('O')

    t = TicTacToe()
    t.play(x_player, o_player, print_game=True)
