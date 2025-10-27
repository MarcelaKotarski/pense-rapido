import customtkinter as ctk
import mysql.connector
from PIL import Image
import random

#Conexão com o banco de dados
def conectar():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",  
        database="pense_rapido"
    )

def clean_screen(janela):
    for widget in janela.winfo_children():
        widget.destroy()

def criar_menu(janela):
    menu_frame = ctk.CTkFrame(janela)
    menu_frame.pack(fill="both", expand=True)
    img = ctk.CTkImage(light_image=Image.open("Penserapido-removebg-preview.png"), size=(550, 350))
    ctk.CTkLabel(menu_frame, text="", image=img).pack(pady=0)
    cadastro = ctk.CTkButton(menu_frame, text="Cadastrar Perguntas", font=("Arial", 25), text_color="white", command=lambda: tela_categorias(janela), width=400, height=60, fg_color="#0056A6", hover_color="#0078D4")
    cadastro.pack(pady=23)
    jogar = ctk.CTkButton(menu_frame, text="Iniciar Quiz", font=("Arial", 25), command=lambda: tela_quiz(janela), width=400, height=60, fg_color="#0056A6", hover_color="#0078D4")
    jogar.pack(pady=20)



def tela_categorias(janela):
    clean_screen(janela)
    frame = ctk.CTkFrame(janela)
    frame.pack(fill="both", expand=True)

    titulo = ctk.CTkLabel(frame, text="ESCOLHER CATEGORIA PARA CADASTRO", font=("Arial", 33, "bold"))
    titulo.pack(pady=60)

    categorias = ["Banco de dados", "História", "Geografia", "Programação", "Manutenção de software"]

    for cat in categorias:
        cat = ctk.CTkButton(frame, text=cat, command=lambda c=cat: tela_cadastro_perguntas(janela, c), font=("Arial", 25),text_color="white", width=400, height=60, fg_color="#FF7B00", hover_color="#FFA046")
        cat.pack(pady=17)
    voltar = ctk.CTkButton(frame, text="Voltar ao Menu", command=lambda: voltar_menu(janela), font=("Arial", 25), text_color="white", width=300, height=50, fg_color="#0056A6", hover_color="#0078D4")
    voltar.pack(pady=22)

def tela_cadastro_perguntas(janela, categoria):
    clean_screen(janela)
    frame = ctk.CTkFrame(janela)
    frame.pack(fill="both", expand=True)

    titulo = ctk.CTkLabel(frame, text=f"CADASTRAR PERGUNTA - CATEGORIA: {categoria}", font=("Arial", 33, "bold"))
    titulo.pack(pady=60)

    pergunta = ctk.CTkLabel(frame, text="Pergunta:", font=("Arial", 25, "bold"))
    pergunta.pack(pady=5)
    pergunta_entry = ctk.CTkEntry(frame, placeholder_text="Digite a pergunta", font=("Arial", 23), height=60, width=750)
    pergunta_entry.pack(pady=15)

    mmm = ctk.CTkLabel(frame, text=" ")
    mmm.pack(pady=8)

    resposta = ctk.CTkLabel(frame, text="Resposta: ", font=("Arial", 25, "bold"))
    resposta.pack(pady=5)
    resposta_entry = ctk.CTkEntry(frame, placeholder_text="Digite a resposta correta (texto livre)", font=("Arial", 23), height=60, width=750)
    resposta_entry.pack(pady=15)

    mmm1 = ctk.CTkLabel(frame, text=" ")
    mmm1.pack(pady=13)

    def salvar():
        pergunta = pergunta_entry.get().strip()
        resposta = resposta_entry.get().strip()

        if not pergunta or not resposta:
            aviso = ctk.CTkLabel(frame, text="Preencha a pergunta e a resposta corretamente!", text_color="red", font=("Arial", 12))
            aviso.pack(pady=10)
            return
        
        try:
            conn = conectar()
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO perguntas (perguntas, respostas, categoria)"
                "VALUES (%s, %s, %s)",
                (pergunta, resposta, categoria)
            )
            conn.commit()
            conn.close()

            sucesso = ctk.CTkLabel(frame, text="Pergunta cadastrada com sucesso!", text_color="green", font=("Arial", 14, "bold"))
            sucesso.pack(pady=20)

            pergunta_entry.delete(0, "end")
            resposta_entry.delete(0, "end")
        
        except mysql.connector.Error as err:
            erro = ctk.CTkLabel(frame, text=f"Erro no banco: {str(err)}", text_color="red", font=("Arial", 12))
            erro.pack(pady=10)

    botao_salvar = ctk.CTkButton(frame, text="Cadastrar", command=salvar, font=("Arial", 25), text_color="white", width=300, height=50, fg_color="#0056A6", hover_color="#0078D4")
    botao_salvar.pack(pady=10)

    def continuar():
        for widget in frame.winfo_children():
            if isinstance(widget, ctk.CTkLabel) and ("sucesso" in str(widget.cget("text")) or "Erro" in str(widget.cget("text")) or "preencha" in str(widget.cget("text"))):
                widget.destroy()
        pergunta_entry.delete(0, "end")
        resposta_entry.delete(0, "end")
    botao_continuar = ctk.CTkButton(frame, text="Continuar", command=continuar, font=("Arial", 25), text_color="white", width=300, height=50, fg_color="#0056A6", hover_color="#0078D4")
    botao_continuar.pack(pady=10)

    botao_voltar = ctk.CTkButton(frame, text="Voltar ao Menu", command=lambda: voltar_menu(janela), font=("Arial", 25), text_color="white", width=300, height=50, fg_color="#0056A6", hover_color="#0078D4")
    botao_voltar.pack(pady=10)

def voltar_menu(janela):
    clean_screen(janela)
    criar_menu(janela)


def tela_quiz(janela):
    clean_screen(janela)
    frame = ctk.CTkFrame(janela)
    frame.pack(fill="both", expand=True)
    titulo = ctk.CTkLabel(frame, text="SELECIONE A CATEGORIA PARA O QUIZ", font=("Arial", 33, "bold"))
    titulo.pack(pady=60)
    categorias = ["Banco de dados", "História", "Geografia", "Programação", "Manutenção de software"]
    for cat in categorias:
        btn = ctk.CTkButton(frame, text=cat, command=lambda c=cat: iniciar_quiz(janela, c), font=("Arial", 25),text_color="white", width=400, height=60, fg_color="#FF7B00", hover_color="#FFA046")
        btn.pack(pady=17)
    
    voltar = ctk.CTkButton(frame, text="Voltar ao Menu", command=lambda: voltar_menu(janela),  font=("Arial", 25), text_color="white", width=300, height=50, fg_color="#0056A6", hover_color="#0078D4")
    voltar.pack(pady=22)

def iniciar_quiz(janela, categoria):
    clean_screen(janela)
    frame = ctk.CTkFrame(janela)
    frame.pack(fill="both", expand=True)
    titulo = ctk.CTkLabel(frame, text=f"QUIZ - CATEGORIA: {categoria}", font=("Arial", 33, "bold"))
    titulo.pack(pady=20)    

    try:

        conn = conectar()
        cursor = conn.cursor()
        
        cursor.execute("SELECT id, perguntas, respostas FROM perguntas WHERE categoria = %s ORDER BY RAND() LIMIT 1", (categoria,))
        resultado = cursor.fetchone()

                
        if resultado:
            id_pergunta, pergunta, resposta_correta = resultado
            
            cursor.execute("SELECT respostas FROM perguntas WHERE categoria = %s AND id != %s ORDER BY RAND() LIMIT 3", (categoria, id_pergunta))
            wrong_answers = [row[0] for row in cursor.fetchall()]
            
            options = wrong_answers + [resposta_correta]
            random.shuffle(options)

            label_pergunta = ctk.CTkLabel(frame, text=pergunta, font=("Arial", 40, "bold"), wraplength=500)
            label_pergunta.pack(pady=120)

            

        conn.close()

        


    except mysql.connector.Error as err:
        erro = ctk.CTkLabel(frame, text=f"Erro: {str(err)}", text_color="red")
        erro.pack(pady=10)   

    btn_resposta = ctk.CTkButton(frame, text="Mostrar Resposta", command=lambda: mostrar_resposta(frame, resposta_correta),   font=("Arial", 25), text_color="white", width=300, height=50, fg_color="#0056A6", hover_color="#0078D4")
    btn_resposta.pack(pady=10)

    btn_proxima = ctk.CTkButton(frame, text="Próxima Pergunta", command=lambda: proxima_pergunta(janela, categoria),   font=("Arial", 25), text_color="white", width=300, height=50, fg_color="#0056A6", hover_color="#0078D4")
    btn_proxima.pack(pady=10)

    btn_voltar = ctk.CTkButton(frame, text="Voltar pro Menu", command=lambda: voltar_menu(janela),   font=("Arial", 25), text_color="white", width=300, height=50, fg_color="#0056A6", hover_color="#0078D4")
    btn_voltar.pack(pady=10)
        
def mostrar_resposta(frame, resposta):
    label_resposta = ctk.CTkLabel(frame, text=f"Resposta: {resposta}", font=("Arial", 25, "bold"), text_color="#FF7B00")
    label_resposta.pack(pady=30)
                    

def proxima_pergunta(janela, categoria):
    iniciar_quiz(janela, categoria)


if __name__=="__main__":
    ctk.set_appearance_mode("system")
    ctk.set_default_color_theme("green")
    janela = ctk.CTk()
    janela.geometry("1280x720")
    janela.title("Pense Rápido")
    criar_menu(janela)
    janela.mainloop()