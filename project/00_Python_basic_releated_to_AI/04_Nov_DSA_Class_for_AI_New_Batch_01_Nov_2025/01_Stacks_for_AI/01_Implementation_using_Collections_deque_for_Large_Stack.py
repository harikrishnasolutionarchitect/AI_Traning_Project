from collections import deque

# Initialize an empty stack (deque)
stack_deque = deque()

# --- Push operation (using append()) ---
stack_deque.append('X')
stack_deque.append('Y')
stack_deque.append('Z')

print("Deque stack after pushes:", stack_deque)
# Output: deque(['X', 'Y', 'Z'])

# --- Pop operation (using pop()) ---
popped_element_deque = stack_deque.pop()
print("Popped element:", popped_element_deque)
# Output: Z

print("Deque stack after pop:", stack_deque)
# Output: deque(['X', 'Y'])
