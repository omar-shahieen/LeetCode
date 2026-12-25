class Solution:
    def snakesAndLadders(self, board: list[list[int]]) -> int:
        
        n = len(board)
        def get_coordinates(square):
            row_from_bottom = (square - 1) // n
            row = n - 1 - row_from_bottom

            col = (square - 1) % n

            if row_from_bottom % 2 == 1:
                col = n - 1 - col

            return row, col

        queue = deque([1])
        visited = set([1])
        moves = 0
        while queue:
            size = len(queue)

            for _ in range(size):
                curr = queue.popleft()

                if curr == n * n:
                    return moves

                for dice in range(1, 7):
                    next_square = curr + dice

                    if next_square > n * n:
                        break

                    # Apply snake or ladder here
                    i,j = get_coordinates(next_square)
                    if board[i][j] != -1 :
                        next_square = board[i][j]


                    if next_square not in visited:
                        visited.add(next_square)
                        queue.append(next_square)

            moves += 1

        return -1
