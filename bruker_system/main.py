import tkinter as tk

def regn_ut(operator):
    try:
        num1 = int(entry1.get())
        num2 = int(entry2.get())
        
        
        
        if operator == "+":
            sum = num1 + num2
            print(sum)
        elif operator == "-":
            sum = num1 - num2
        elif operator == "*":
            sum = num1 * num2
        elif operator == "/":
            if num2 != 0:
                sum = num1 / num2
            else:
                resultat_label.config(text=f"Kan ikke dele på 0")
        
        resultat_label.config(text=f"Resultat: {sum}")
    
    except ValueError:
         resultat_label.config(text="Skriv inn gyldige tall!")
   

root = tk.Tk()
root.title("Kalkulator")

# Inndata
entry1 = tk.Entry(root)
entry1.pack()

entry2 = tk.Entry(root)
entry2.pack()

# Knapper
tk.Button(root, text="+", command=lambda: regn_ut("+")).pack()
tk.Button(root, text="-", command=lambda: regn_ut("-")).pack()
tk.Button(root, text="*", command=lambda: regn_ut("*")).pack()
tk.Button(root, text="/", command=lambda: regn_ut("/")).pack()

# Resultat
resultat_label = tk.Label(root, text="Resultat:")
resultat_label.pack()




root.mainloop()
