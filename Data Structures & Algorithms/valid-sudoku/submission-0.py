class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        n=9

        for i in range(n):
            row_map={}
            col_map={}
            for j in range(n):
                if board[i][j] in row_map:
                    return False
                elif board[i][j]==".":
                    pass
                else:
                    row_map[board[i][j]]=1
                
                if board[j][i] in col_map:
                    return False
                elif board[j][i]==".":
                    pass
                else:
                    col_map[board[j][i]]=1


        # how to check for the squares
        # find the box no. by (r//3,c//3)  
        # put it in a dictionary of set[for easy O(1) searching]
        box_map = defaultdict(set)

        for i in range(n):
            for j in range(n):
                val = board[i][j]
                if val ==".":
                    continue
                box = (i//3,j//3) 
                if val in box_map[box]:
                    return False
                box_map[box].add(val)

        return True
        
                    









