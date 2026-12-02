class Solution {
    /**
     * @param {character[][]} grid
     * @return {number}
     */
    numIslands(grid) {
        const rows = grid.length;
        const cols = grid[0].length;
        const visited = new Set();
        const directions = [
            [-1, 0],
            [1, 0],
            [0, -1],
            [0, 1]
        ];
        let length = 0;

        const dfs = (r, c) => {
            for (const [dr, dc] of directions) {
                const nr = r + dr;
                const nc = c + dc;
                const key = `${nr},${nc}`
                
                if (nr < 0 || nr >= rows ||
                    nc < 0 || nc >= cols ||
                    grid[nr][nc] === '0' ||
                    visited.has(key)) {
                        continue;
                    }

                visited.add(key);
                dfs(nr, nc);
            }
        }

        for (let i = 0; i < rows; i++) {
            for (let j = 0; j < cols; j++) {
                if (grid[i][j] === '1' && !visited.has(`${i},${j}`)) {
                    dfs(i, j);
                    length += 1;
                }
            }
        }

        return length;
    }
}
