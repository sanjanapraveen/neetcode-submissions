class MinStack:

    def __init__(self):
        self.stack=[]
        self.min_stack=[] #calculate min and append to stack
        

    def push(self, val: int) -> None:
        if len(self.stack )>0:
            min = self.min_stack[-1]
            if min >val:
                self.min_stack.append(val)
                self.stack.append(val)
            else:
                self.min_stack.append(min)
                self.stack.append(val) 
        else:
            self.stack.append(val) 
            self.min_stack.append(val)     

    def pop(self) -> None:
        if len(self.stack)>0 and len(self.min_stack)> 0:
            self.min_stack.pop()
            self.stack.pop()

    def top(self) -> int:
        if len(self.stack)>0:
            return self.stack[-1]
        return 0
        

    def getMin(self) -> int:
        if len(self.min_stack)>0:
            return self.min_stack[-1]
        return 0
        
