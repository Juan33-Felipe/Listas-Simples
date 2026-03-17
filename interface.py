import tkinter as tk
from tkinter import messagebox
from Main import TaskList

class App:
    def __init__(self, root):
        self.todo_list = TaskList()
        self.root = root
        self.root.title("Gestor de Tareas")
        self.root.geometry("450x500")
        self.root.configure(bg="#f4f4f4")

        tk.Label(root, text="Descripcion de la tarea:", bg="#f4f4f4", font=("Arial", 10)).pack(pady=10)
        self.entry = tk.Entry(root, width=40, font=("Arial", 11))
        self.entry.pack(pady=5)

        self.btn_add = tk.Button(root, text="Adicionar Tarea", command=self.add, 
                                 width=20, bg="#28a745", fg="white", 
                                 font=("Arial", 10, "bold"))
        self.btn_add.pack(pady=10)

        self.btn_show = tk.Button(root, text="Imprimir Lista", command=self.show, 
                                  width=20, bg="#007bff", fg="white", 
                                  font=("Arial", 10, "bold"))
        self.btn_show.pack(pady=10)

        self.display = tk.Text(root, height=15, width=50, font=("Consolas", 10), bg="white", state="disabled")
        self.display.pack(pady=15)

    def add(self):
        val = self.entry.get()
        if val:
            self.todo_list.add_task(val)
            self.entry.delete(0, tk.END)
            messagebox.showinfo("Sistema", "Nodo adicionado")

    def show(self):
        self.display.config(state="normal")
        self.display.delete('1.0', tk.END)
        current = self.todo_list.get_head()
        
        if current is None:
            self.display.insert(tk.END, "La lista esta vacia")
        else:
            while current is not None:
                # Salida directa de la informacion del nodo
                self.display.insert(tk.END, f"Tarea: {current.description}\n")
                self.display.insert(tk.END, "-" * 40 + "\n")
                current = current.next
        
        self.display.config(state="disabled")

if __name__ == "__main__":
    window = tk.Tk()
    application = App(window)
    window.mainloop()