# Stack Applications

Two questions to recognise: "is this the most recent item?" → push it. "Does the newest item match the one below?" → pop and compare.

## Balanced brackets
```python
def is_balanced(s):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in s:
        if ch in "([{":
            stack.append(ch)                 # an opening bracket: remember it
        elif ch in pairs:
            if not stack or stack[-1] != pairs[ch]:
                return False                 # wrong closer, or nothing to close
            stack.pop()                      # matches the newest opener
    return not stack                         # leftovers = unclosed openers
```
`"([]){}"` → True, `"([)]"` → False, `"(()"` → False.

## Remove adjacent duplicates
```python
def squash(s):                # "abbaca" → "ca"
    stack = []
    for ch in s:
        if stack and stack[-1] == ch:
            stack.pop()       # cancels the pair
        else:
            stack.append(ch)
    return "".join(stack)
```

## Reverse a string
```python
def reverse_string(s):
    stack = []
    for ch in s:
        stack.append(ch)
    return "".join(stack.pop() for _ in range(len(s)))
```

## Evaluate postfix (RPN)
Postfix `"3 4 +"` means `3 + 4`: push numbers; on an operator pop two and push the result.
```python
def eval_rpn(tokens):
    stack = []
    for t in tokens:
        if t in "+-*/":
            b, a = stack.pop(), stack.pop()
            if t == "+":   stack.append(a + b)
            elif t == "-": stack.append(a - b)
            elif t == "*": stack.append(a * b)
            else:          stack.append(int(a / b))
        else:
            stack.append(int(t))
    return stack[0]
```

## Try it yourself
- Check whether a string of `(` and `)` is balanced.
- Simplify `"/home//foo/"` to `"/home/foo"` — split by `/`, push names, `".."` pops.
- Remove adjacent duplicates from `"azxxzy"`.
