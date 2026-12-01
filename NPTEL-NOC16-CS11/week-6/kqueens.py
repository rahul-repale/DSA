def initialize(board, n):
  for key in ['queen', 'row', 'column', 'nwtose', 'swtone']:
    board[key] = {}
  for i in range(n):
    board['queen'][i] = -1
    board['row'][i] = 0
    board['column'][i] = 0
  for i in range(-(n-1), n):
    board['nwtose'][i] = 0
  for i in range(2*n-1):
    board['swtone'][i] = 0
   
def printBoard(board):
  solution = []
  queenArray = sorted(board['queen'].keys())
  for row in queenArray:
    solutionString = ""
    for column in range(len(queenArray)):
      if column == board['queen'][row]:
        solutionString += "Q"
      else:
        solutionString += "."
    solution.append(solutionString)
  return solution

def free(i, j, board):
  return(board['row'][i] == 0 and board['column'][j] == 0 and board['swtone'][j+i] == 0 and board['nwtose'][j-i] == 0)
        
def addQueen(i, j, board):
  board['queen'][i] = j
  board['row'][i] = 1
  board['column'][j] = 1
  board['nwtose'][j-i] = 1
  board['swtone'][j+i] = 1
  
def undoQueen(i, j, board):
  board['queen'][i] = -1
  board['row'][i] = 0
  board['column'][j] = 0
  board['nwtose'][j-i] = 0
  board['swtone'][j+i] = 0
  
def placeQueen(i, board, allSoln):
  n = len(board['queen'].keys())
  for j in range(n):
    if free(i, j, board):
      addQueen(i, j, board)
      if i == n-1:
        allSoln.append(printBoard(board))
      else:
        placeQueen(i+1, board, allSoln)
      undoQueen(i, j, board)
  return allSoln
  
board = {}
n = int(input("how many queens: "))
initialize(board, n)
print(placeQueen(0, board, []))