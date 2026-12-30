class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = defaultdict(set)
        cols = defaultdict(set)
        boxes = defaultdict(set)
        for i in range(9):
            for j in range(9):
                it = board[i][j]
                if (it in rows[i]) or (it in cols[j]) or (it in boxes[i//3,j//3]):
                    return False;
                elif (it != '.'):
                    rows[i].add(it)
                    cols[j].add(it)
                    boxes[ i // 3, j // 3].add(it)
        return True