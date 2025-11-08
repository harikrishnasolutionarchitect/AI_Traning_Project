# Create a queue
queue = []

# Enqueue (add) elements
queue.append('A')
queue.append('B')
queue.append('C')
print(f"Queue after enqueue: {queue}")

# Dequeue (remove) elements
popped_element = queue.pop(0) 
print(f"Dequeued element: {popped_element}")
print(f"Queue after dequeue: {queue}")
