import queue

# Create a thread-safe queue with infinite size (maxsize=0)
q = queue.Queue(maxsize=0)

# Enqueue (add) elements
q.put('A')
q.put('B')
q.put('C')

print(f"Queue size: {q.qsize()}")

# Dequeue (remove) elements
popped_element = q.get()
print(f"Dequeued element: {popped_element}")
print(f"Queue size after dequeue: {q.qsize()}")

# Indicate that a task is done (useful in worker thread scenarios)
q.task_done()
