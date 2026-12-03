/**
 * // Definition for a Node.
 * class Node {
 *     constructor(val = 0, neighbors = []) {
 *       this.val = val;
 *       this.neighbors = neighbors;
 *     }
 * }
 */

class Solution {
    /**
     * @param {Node} node
     * @return {Node}
     */
    cloneGraph(node) {
        const oldToNew = new Map();

        const dfs = (cur) => {
            if (!cur) return null;

            if (oldToNew.has(cur)) {
                return oldToNew.get(cur);
            }

            const copy = new Node(cur.val);
            oldToNew.set(cur, copy);

            for (let i = 0; i < cur.neighbors.length; i++) {
                copy.neighbors.push(dfs(cur.neighbors[i]));
            }

            return copy
        }

        return dfs(node);
    }
}
