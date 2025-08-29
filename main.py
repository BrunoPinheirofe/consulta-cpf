import tkinter as tk
from tkinter.simpledialog import Dialog

from validate import valida_cpf, valida_data
from api import get_cpf_situation


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Validador de CPF")
        self.geometry("400x200")
        self.minsize(800, 300)
        
        self.label = tk.Label(self, text="Digite o CPF:")
        self.label.pack(pady=10)
        
        
        self.label_cpf = tk.Label(self, text="CPF:xxx.xxx.xxx-xx")
        self.label_cpf.pack(pady=10)

        self.input_cpf = tk.Entry(self)
        self.input_cpf.pack(pady=5)


        self.label_data_nascimento = tk.Label(self, text="Digite a Data de Nascimento (DD/MM/AAAA):")
        self.label_data_nascimento.pack(pady=10)
        
        self.input_data_nascimento = tk.Entry(self)
        self.input_data_nascimento.pack(pady=5)

        self.button = tk.Button(self, text="Validar", command=self.button_action)
        self.button.pack(pady=5)

        

    def mostra_cpf(self):
        win_result = tk.Toplevel(self)
        win_result.title("Resultado da Validação")
        win_result.geometry("500x400")

        result, code = get_cpf_situation(self.input_cpf.get(), self.input_data_nascimento.get())

        if code != 200:
            message = tk.Message(win_result, text=f"Erro ao consultar CPF: {result.get('message', 'Unknown error')}", width=250, font=("Arial", 12, "bold"))
            message.pack(pady=10)
        else:
            
            result = result['data']
            texto = f"""
            Nome: {result['name']}
            Status: {result['status']}
            Situacao: {result['situation']}
            Data de Nascimento: {result['birthDate']}
            CPF: {result['cpfNumber']}
            Data da Inscrição: {result['registrationDate']}
            """
            message = tk.Message(win_result, text=texto, width=250, font=("Arial", 12, "bold"))
            message.pack(pady=10)
            win_result.mainloop()
            
            
            

        button_fechar = tk.Button(win_result, text="Fechar", command=win_result.destroy)
        button_fechar.pack(pady=5)

    def button_action(self):
        print("Botão clicado!")
        print(valida_cpf(self.input_cpf.get()))
        if valida_cpf(self.input_cpf.get()):
            if valida_data(self.input_data_nascimento.get()):
                self.mostra_cpf()
                return
            else:
                message = tk.Message(self,text=f"Data de Nascimento Inválida", width=250, font=("Arial", 12, "bold"), fg="red")
                message.pack(pady=10)
        else:
            message = tk.Message(self,text=f"CPF Inválido", width=250, font=("Arial", 12, "bold"), fg="red")
            message.pack(pady=10)

app = App()
app.mainloop()