                       
class stack:
    def __init__(self):
         self.text=""
         self.undo_stack=[]
         self.redo_stack=[]
         
    def write(self,new_stack):
        self.undo_stack.append(self.text)
        self.text=self.text+new_stack
        self.redo_stack.clear()
        print('text added')
        
    def undo(self):
        if len(self.undo_stack)==0:
            print('nothing to undo')
            
        self.redo_stack.append(self.text)
        self.text=self.undo_stack.pop()
        
    def redo(self):
        if len(self.redo_stack)==0:
            print('nothing to redo')
        self.undo_stack.append(self.text)
        self.text=self.redo_stack.pop()
        
    def display(self):
         return self.text
        
s=stack()
s.write('''Mahatma Gandhi, also known as Mohandas Karamchand Gandhi''')                   
s.write("""non-violence in the world.""") 
s.write("""played a decisive role in India’s struggle """)    

print("before undo:" , s.display())                             
s.undo()
s.undo()
s.redo()
print("after redo:" , s.display())
