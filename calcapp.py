import tkinter as tk
from tkinter import ttk

# TODO: add keyboard support if i get to it


class Calc:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("calc")
        self.root.resizable(False, False)
                                
        self.entry_var = tk.StringVar()
        self.entry_var.set("0")
        self.current = "0"
        self.waiting_for_operand = True
        self.op = None
        self.last = None
                
        self._build_ui()
            
    def _build_ui(self):
         # display
        entry = ttk.Entry(self.root, textvariable=self.entry_var, 
                        font=("Consolas", 20), justify="right")
        entry.grid(row=0, column=0, columnspan=4, sticky="nsew", padx=5, pady=5)
                                
        # button layout
        btns = [
            ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
            ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
            ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
            ('0', 4, 0), ('.', 4, 1), ('=', 4, 2), ('+', 4, 3),
            ('C', 5, 0)
        ]
        
        for txt, row, col in btns:
            btn = tk.Button(self.root, text=txt, font=("Consolas", 12),
                        width=5, height=2,
                        command=lambda x=txt: self._click(x))
            btn.grid(row=row, column=col, padx=2, pady=2)
                            
        # make cols expand a bit
        for i in range(4):
            self.root.columnconfigure(i, weight=1)
        for i in range(6):
            self.root.rowconfigure(i, weight=1)
                                            
    def _click(self, char):
                
        if char == 'C':
            self.current = "0"
            self.waiting_for_operand = True
            self.op = None
            self.last = None
            self.entry_var.set("0")
            return
                                
        if char in "0123456789.":
            if self.waiting_for_operand:
                self.current = char if char != '.' else "0."
                self.waiting_for_operand = False
            else:
                if char == '.' and '.' in self.current:
                    return
                self.current += char
            self.entry_var.set(self.current)
                                                    
        elif char in "+-*/":
            if self.op and not self.waiting_for_operand:
                self._compute()
                self.op = char
                self.last = float(self.current) if '.' in self.current else int(self.current)
                self.waiting_for_operand = True
                                                                    
        elif char == '=':
            if self.op is None or self.waiting_for_operand:
                return
            self._compute()
            self.op = None
            self.waiting_for_operand = True
                         
    def _compute(self):
        if self.op is None or self.last is None:
            return
                        
        cur = float(self.current) if '.' in self.current else int(self.current)
        

        try:
            if self.op == '+':
                res = self.last + cur
            elif self.op == '-':
                res = self.last - cur
            elif self.op == '*':
                res = self.last * cur
            elif self.op == '/':
                                            
                if cur == 0:
                    res = 0
                else:
                    res = self.last / cur
            else:
                return
        except:
            return
        
        if isinstance(res, float) and res.is_integer():
            res = int(res)
                            
        self.current = str(res)
        self.entry_var.set(self.current)
        self.last = res
        self.waiting_for_operand = True
    
    def run(self):
        self.root.mainloop()
                

if __name__ == "__main__":
    c = Calc()
    c.run() 
            