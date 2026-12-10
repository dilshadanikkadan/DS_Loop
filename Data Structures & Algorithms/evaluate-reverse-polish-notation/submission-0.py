class Solution:
    def evalRPN(self, tokens: list[str]) -> int:

        stack =[]

        for char in tokens:
            if char == '+':
                 first_el = int(stack.pop())
                 second_el = int(stack.pop())
                 stack.append(first_el+second_el)

                 continue
            if  char == '-' :
                first_el = int(stack.pop())
                second_el = int(stack.pop())
                stack.append(second_el - first_el)
                continue
            if char == '*':
                first_el = int(stack.pop())
                second_el = int(stack.pop())
                stack.append(first_el * second_el)
                continue
            if char == '/':
                first_el = int(stack.pop())
                second_el = int(stack.pop())
                stack.append(second_el / first_el) 
                continue 
            stack.append(char)
        return int(stack.pop())    
        