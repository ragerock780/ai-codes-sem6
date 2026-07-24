board = []
for i in range(3):
    c_row = []
    for j in range(3):
        c_row.append('_')
    board.append(c_row)


def minimax(is_max):
    if checkwins('X'):
        return 10
    if checkwins('O'):
        return -10
    if is_full():
        return 0

    if is_max:
        best = -1000
        for i in range(3):
            for j in range(3):
                if board[i][j] == '_':
                    board[i][j] = 'O'
                    best = max(best, minimax(False))
                    board[i][j] = '_'
        return best
    else:
        best = 1000
        for i in range(3):
            for j in range(3):
                if board[i][j] == '_':
                    board[i][j] = 'X'
                    best = min(best, minimax(True))
                    board[i][j] = '_'
        return best


def best_move():
    best_score = -1000
    move = None
    for i in range(3):
        for j in range(3):
            if board[i][j] == '_':
                board[i][j] = 'O'
                score = minimax(False)
                board[i][j] = '_'
                if score > best_score:
                    best_score = score
                    move = (i, j)
    return move


def checkwins(player):
    for row in board:
        row_win = True
        for cell in row:
            if cell != player:
                row_win = False
                break
        if row_win:
            return True

    for col in range(3):
        col_win = True
        for row in range(3):
            if board[row][col] != player:
                col_win = False
                break
        if col_win:
            return True

    diag = True
    for i in range(3):
        if board[i][i] != player:
            diag = False
            break
    if diag:
        return True

    rev_diag = True
    for i in range(3):
        if board[i][2 - i] != player:
            rev_diag = False
            break
    if rev_diag:
        return True

    return False


def is_full():
    for i in range(3):
        for j in range(3):
            if board[i][j] == '_':
                return False
    return True


def print_board():
    for row in board:
        print(' '.join(row))
    print()


def play():
    print_board()
    while True:
        try:
            r, c = map(int, input("Enter row and column (0-2 separated by space): ").split())
        except ValueError:
            print("Please enter two integers separated by a space.")
            continue

        if r not in range(3) or c not in range(3):
            print("Row and column must be between 0 and 2.")
            continue

        if board[r][c] == '_':
            board[r][c] = 'X'
            print_board()

            if checkwins('X'):
                print("Player won")
                break
            if is_full():
                print("Draw")
                break

            move = best_move()
            if move is None:
                print("Draw")
                break

            board[move[0]][move[1]] = 'O'
            print("Computer move:")
            print_board()

            if checkwins('O'):
                print("Computer won")
                break
            if is_full():
                print("Draw")
                break
        else:
            print("Cell is already taken. Try another move.")


play()





