import tkinter as tk
from tkinter import messagebox

class KDSApp:
    def __init__(self, root):
        self.root = root
        self.root.title("ZapKittchen")
        self.root.geometry("600x400")
        self.root.configure(bg="#E8F2FF")  

        self.pedido_id = 1
        self.pedidos_widgets = []

   
        tk.Label(
            root, text="ZapKittchen", font=("Arial", 20, "bold"),
            bg="#E8F2FF", fg="#1A4A7A"
        ).pack(pady=10)

        
        self.area_pedidos = tk.Frame(root, bg="#E8F2FF")
        self.area_pedidos.pack(fill="both", expand=True)

        
        frame_btn = tk.Frame(root, bg="#E8F2FF")
        frame_btn.pack(pady=10)

        btn_criar = tk.Button(
            frame_btn, text="Criar Pedido", font=("Arial", 14),
            bg="#BFDFFF", activebackground="#A3D0FF",
            fg="#003366", width=12,
            command=self.janela_criar_pedido
        )
        btn_criar.grid(row=0, column=0, padx=10)

        btn_apagar = tk.Button(
            frame_btn, text="Apagar Pedido", font=("Arial", 14),
            bg="#FFCCCC", activebackground="#FFB3B3",
            fg="#660000", width=12,
            command=self.apagar_pedido
        )
        btn_apagar.grid(row=0, column=1, padx=10)

   
    def janela_criar_pedido(self):
        janela = tk.Toplevel(self.root)
        janela.title("Novo Pedido")
        janela.geometry("300x250")
        janela.configure(bg="#E8F2FF")
        janela.grab_set()

        tk.Label(
            janela, text="Detalhes do Pedido:",
            font=("Arial", 12), bg="#E8F2FF", fg="#1A4A7A"
        ).pack(pady=10)

        txt_det = tk.Text(janela, width=30, height=5, bg="#FFFFFF")
        txt_det.pack(pady=5)

        frame = tk.Frame(janela, bg="#E8F2FF")
        frame.pack(pady=10)

        def confirmar():
            detalhes = txt_det.get("1.0", tk.END).strip()
            self.criar_pedido(detalhes)
            janela.destroy()

        tk.Button(
            frame, text="Confirmar", font=("Arial", 12), width=10,
            bg="#BFDFFF", activebackground="#A3D0FF", fg="#003366",
            command=confirmar
        ).grid(row=0, column=0, padx=10)

        tk.Button(
            frame, text="Cancelar", font=("Arial", 12), width=10,
            bg="#FFCCCC", activebackground="#FFB3B3", fg="#660000",
            command=janela.destroy
        ).grid(row=0, column=1, padx=10)

   
    def criar_pedido(self, detalhes):
        texto = f"Pedido #{self.pedido_id}\n{detalhes}"

        card = tk.Frame(
            self.area_pedidos,
            bg="#CFE4FF",           
            bd=2, relief="ridge"
        )
        label = tk.Label(
            card, text=texto, font=("Arial", 12),
            bg="#CFE4FF", fg="#0D2C4A", justify="left"
        )
        label.pack(padx=10, pady=10)

        self.pedidos_widgets.append(card)
        self.organizar_grid()

        self.pedido_id += 1

  
    def organizar_grid(self):
        for i, card in enumerate(self.pedidos_widgets):
            card.grid(row=i // 2, column=i % 2, padx=10, pady=10)

  
    def apagar_pedido(self):
        if not self.pedidos_widgets:
            messagebox.showwarning("Atenção", "Nenhum pedido para apagar.")
            return

        card = self.pedidos_widgets.pop()
        card.destroy()
        self.organizar_grid()

        if len(self.pedidos_widgets) == 0:
            self.pedido_id = 1



root = tk.Tk()
app = KDSApp(root)
root.mainloop()
