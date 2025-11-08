from collections import deque

# Create a queue
queue = deque()

# Enqueue (add) elements
queue.append('A')
queue.append('B')
queue.append('C')
print(f"Queue after enqueue: {list(queue)}")

# Dequeue (remove) elements (removes the first item added, 'A')
popped_element = queue.popleft()
print(f"Dequeued element: {popped_element}")
print(f"Queue after dequeue: {list(queue)}")

# Peek (view the first element without removing it)
front_element = queue[0]
print(f"Front element (peek): {front_element}")

# Check if empty
is_empty = not bool(queue)
print(f"Is queue empty?: {is_empty}")
