# Initialize an empty stack (list)
stack = []

# --- Push operation (using append()) ---
stack.append('A')
stack.append('B')
stack.append('C')

print("Stack after pushes:", stack)
# Output: Stack after pushes: ['A', 'B', 'C']

# --- Pop operation (using pop()) ---
popped_element = stack.pop()
print("Popped element:", popped_element)
# Output: Popped element: C

print("Stack after pop:", stack)
# Output: Stack after pop: ['A', 'B']

# --- Peek operation (view top element without removing) ---
# Access the last element using index -1
if stack:
    top_element = stack[-1]
    print("Top element (peek):", top_element)
    # Output: Top element (peek): B
else:
    print("Stack is empty")

# --- Check if empty ---
is_empty = len(stack) == 0
print("Is stack empty?", is_empty)
# Output: Is stack empty? False
