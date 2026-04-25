import random
import time
import pandas as pd
import matplotlib.pyplot as plt
from collections import deque

def generate_data(size):
    return random.sample(range(size * 10), size)

class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

def insert(root, value):
    if root is None:
        return Node(value)

    current = root
    while True:
        if value < current.value:
            if current.left is None:
                current.left = Node(value)
                break
            current = current.left
        else:
            if current.right is None:
                current.right = Node(value)
                break
            current = current.right

    return root

def bfs_tree(root, goal):
    queue = deque([root])
    while queue:
        node = queue.popleft()
        if node.value == goal:
            return True
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
    return False

def dfs_tree(root, goal):
    stack = [root]
    while stack:
        node = stack.pop()
        if node.value == goal:
            return True
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)
    return False

def measure_time(func, *args):
    start = time.time()
    func(*args)
    end = time.time()
    return end - start

sizes = [1000, 5000, 10000, 20000, 40000]

results = []

for size in sizes:
    print(f"\nProcessing size: {size}")

    data = generate_data(size)

    root = None
    for num in data:
        root = insert(root, num)

    goal = data[len(data) - 220]

    bfs_time = measure_time(bfs_tree, root, goal)
    dfs_time = measure_time(dfs_tree, root, goal)

    print(f"BFS Time: {bfs_time:.6f} sec")
    print(f"DFS Time: {dfs_time:.6f} sec")

    results.append((size, bfs_time, dfs_time))

df = pd.DataFrame(results, columns=["Size", "BFS Time", "DFS Time"])

print("\nFinal Results:\n")
print(df)

plt.figure()
plt.bar(df["Size"], df["BFS Time"])
plt.title("BFS Time vs Input Size")
plt.xlabel("Input Size")
plt.ylabel("Time (seconds)")
plt.tight_layout()
plt.show()

plt.figure()
plt.bar(df["Size"], df["DFS Time"])
plt.title("DFS Time vs Input Size")
plt.xlabel("Input Size")
plt.ylabel("Time (seconds)")
plt.tight_layout()
plt.show()