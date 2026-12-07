from collections import defaultdict
class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = defaultdict(set)
        cols = defaultdict(set)
        box = defaultdict(set)
        
        for r in range(len(board)):
            for c in range(len(board)):
                val = board[r][c]
                box_idx = (r // 3, c // 3)

                if val == ".":
                    continue

                if val in rows[r] or val in cols[c] or val in box[box_idx]:
                    return False
                
                rows[r].add(val)
                cols[c].add(val)
                box[box_idx].add(val)
        
        return True