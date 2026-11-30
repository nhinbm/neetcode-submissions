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
        if (!node) return null;

        const oldToNew = new Map();
        const queue = new Queue();

        // node 1 
        oldToNew.set(node, new Node(node.val));
        queue.push(node);

        // loop
        while(!queue.isEmpty()) {
            let cur = queue.dequeue();
            
            for (let i = 0; i < cur.neighbors.length; i++) {
                if (!oldToNew.has(cur.neighbors[i])) {
                    oldToNew.set(cur.neighbors[i], new Node(cur.neighbors[i].val));
                    queue.push(cur.neighbors[i]);
                }
                oldToNew.get(cur).neighbors.push(oldToNew.get(cur.neighbors[i]));
            }
        }

        return oldToNew.get(node);
    }


}
