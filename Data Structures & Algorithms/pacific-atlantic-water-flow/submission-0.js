class Solution {
    /**
     * @param {number[][]} heights
     * @return {number[][]}
     */
    pacificAtlantic(heights) {
        const rows = heights.length;
        const cols = heights[0].length;

        const pacific = new Set();
        const atlantic = new Set();

        const directions = [[-1, 0], [1, 0], [0, -1], [0, 1]];

        const pacificQueue = [];
        const atlanticQueue = [];

       // Khởi tạo queue cho pacific và atlantic
       // pacific
       for (let c = 0; c < cols; c++) {
        pacificQueue.push([0, c]);
        pacific.add(`0,${c}`);
       }

       for (let r = 0; r < rows; r++) {
        pacificQueue.push([r, 0]);
        pacific.add(`${r},0`);
       } 

       // atlantic
       for (let c = 0; c < cols; c++) {
        atlanticQueue.push([rows - 1, c]);
        atlantic.add(`${rows - 1},${c}`);
       }

       for (let r = 0; r < rows; r++) {
        atlanticQueue.push([r, cols - 1]);
        atlantic.add(`${r},${cols - 1}`);
       }

       const bfs = (queue, visited) => {
        let head = 0;

        while (head < queue.length) {
            const [r, c] = queue[head++];

            for (const [dr, dc] of directions) {
                const nr = r + dr;
                const nc = c + dc;

                // 1. Kiểm tra biên
                if (nr < 0 || nr >= rows ||
                    nc < 0 || nc >= cols) {
                        continue;
                    }
                
                // 2. Đã visited
                const key = `${nr},${nc}`;
                if (visited.has(key)) {
                    continue;
                }

                // 3. Độ cao
                if (heights[nr][nc] < heights[r][c]) {
                    continue;
                }

                visited.add(`${nr},${nc}`);
                queue.push([nr, nc]);
            }
        }
       }

       bfs(pacificQueue, pacific);
       bfs(atlanticQueue, atlantic);

       // Lấy giao hai sets
       const results = [];

       for (const pos of pacific) {
        if (atlantic.has(pos)) {
            results.push(pos.split(",").map(Number));
        }
       }

       return results;
    }
}
