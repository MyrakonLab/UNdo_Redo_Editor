# Undo / Redo Text Editor

class TextEditor:
    def __init__ (self):
        self.text = ""
        self.undo_stack = []
        self.redo_stack = []
        
        
    
    def type(self, text):
        self.undo_stack.append(self.text)
        self.text += text
        self.redo_stack.clear()
        
    
    
    def show(self):
        print(f"Text:{self.text}")
    
    
    
    def undo(self):
        if not self.undo_stack:
            print("Nothing to Undo.")
            return
        self.redo_stack.append(self.text)
        self.text = self.undo_stack.pop()
        
    
    
    def redo(self):
        if not self.redo_stack:
            print("Nothing to Redo.")
            return
        self.undo_stack.append(self.text)
        self.text = self.redo_stack.pop() 
        
        

if __name__ == "__main__":
    editor = TextEditor()
    print("Commands: type <text> | undo | redo | show | quit")

    while True:
        command = input("> ").strip()

        if command == "quit":
            break
        elif command == "undo":
            editor.undo()
        elif command == "redo":
            editor.redo()
        elif command == "show":
            editor.show()
        elif command.startswith("type "):
            editor.type(command[5:])
        else:
            print("Unknown command.")        
