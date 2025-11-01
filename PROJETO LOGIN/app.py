import customtkinter as ctk

# --- DEFINIÇÃO DAS SENHAS CORRETAS ---
SENHA_CORRETA_1 = "12345678"
SENHA_CORRETA_2 = "012345678"
SENHA_EXTRA_CORRETA = "abcdefgh"


# Configuração aparência
ctk.set_appearance_mode('dark')

# --- FUNÇÕES DE VALIDAÇÃO E RESET ---

def resetar_formulario():
    """
    Função para resetar a interface ao estado inicial.
    Chamada pelo botão 'Tentar Novamente'.
    """
    # 1. Limpar e Habilitar os campos de senha
    campo_senha1.delete(0, 'end') # Apaga o texto
    campo_senha1.configure(state='normal') # Reabilita
    campo_senha2.delete(0, 'end')
    campo_senha2.configure(state='normal')
    campo_senha_extra.delete(0, 'end')
    campo_senha_extra.configure(state='normal')

    # 2. Habilitar o botão de login e resetar o comando/texto
    botao_login.configure(state='normal', text='Login', command=validar_login_principal)

    # 3. Limpar a mensagem de resultado
    resultado_login.configure(text='')

    # 4. Esconder os campos de Senha Extra
    label_senha_extra.pack_forget()
    campo_senha_extra.pack_forget()

    # 5. Esconder o botão de 'Tentar Novamente'
    botao_resetar.pack_forget()

    # 6. Mostrar os campos de Senha 1 e Senha 2 (na ordem correta)
    #    (Usamos 'before' para garantir que apareçam antes do botão de login)
    label_senha1.pack(pady=10, before=botao_login)
    campo_senha1.pack(pady=10, before=botao_login)
    label_senha2.pack(pady=10, before=botao_login)
    campo_senha2.pack(pady=10, before=botao_login)


def validar_login_principal():
    """
    Verifica as DUAS primeiras senhas.
    """
    s1 = campo_senha1.get()
    s2 = campo_senha2.get()

    if s1 == SENHA_CORRETA_1 and s2 == SENHA_CORRETA_2:
        resultado_login.configure(text='ACESSO PERMITIDO!\nBem-vindo.', text_color='green')
        # Desabilita os campos e mostra o botão de reset
        campo_senha1.configure(state='disabled')
        campo_senha2.configure(state='disabled')
        botao_login.configure(state='disabled')
        botao_resetar.pack(pady=10) # <-- NOVO: Mostra o botão de reset
    
    else:
        resultado_login.configure(text='Senhas principais incorretas.\nTente a senha de recuperação.', text_color='orange')
        
        # Esconde os campos de Senha 1 e Senha 2
        label_senha1.pack_forget()
        campo_senha1.pack_forget()
        label_senha2.pack_forget()
        campo_senha2.pack_forget()
        
        # Mostra os campos de Senha Extra
        label_senha_extra.pack(pady=10, before=botao_login)
        campo_senha_extra.pack(pady=10, before=botao_login)
        
        # Muda o botão de login para validar a senha extra
        botao_login.configure(text='Validar Senha Extra', command=validar_senha_extra)

def validar_senha_extra():
    """
    Verifica apenas a Senha Extra.
    """
    s_extra = campo_senha_extra.get()

    if s_extra == SENHA_EXTRA_CORRETA:
        resultado_login.configure(text='ACESSO PERMITIDO (via recuperação).', text_color='green')
    else:
        resultado_login.configure(text='ACESSO NEGADO.\nSenha extra incorreta.', text_color='red')

    # Desabilita os campos e mostra o botão de reset, INDEPENDENTE do resultado
    campo_senha_extra.configure(state='disabled')
    botao_login.configure(state='disabled')
    botao_resetar.pack(pady=10) # <-- NOVO: Mostra o botão de reset


# --- CRIAÇÃO DA JANELA PRINCIPAL ---
app = ctk.CTk()
app.title('Sistema de Login APS')
app.geometry('400x500') # Aumentei a altura para o novo botão

# --- CRIAÇÃO DOS CAMPOS ---

# 1. Campos Principais (Senha 1 e 2)
label_senha1 = ctk.CTkLabel(app, text='Senha 1')
label_senha1.pack(pady=10)
campo_senha1 = ctk.CTkEntry(app, placeholder_text='Digite a Senha 1', show='*')
campo_senha1.pack(pady=10)

label_senha2 = ctk.CTkLabel(app, text='Senha 2')
label_senha2.pack(pady=10)
campo_senha2 = ctk.CTkEntry(app, placeholder_text='Digite a Senha 2', show='*')
campo_senha2.pack(pady=10)

# 2. Campos de recuperação (Inicialmente ocultos)
label_senha_extra = ctk.CTkLabel(app, text='Senha Extra (Recuperação)')
campo_senha_extra = ctk.CTkEntry(app, placeholder_text='Digite a senha de recuperação', show='*')

# 3. Botões e Feedback
# Botão de Login (começa chamando a função principal)
botao_login = ctk.CTkButton(app, text='Login', command=validar_login_principal)
botao_login.pack(pady=20)

# Campo feedback de login
resultado_login = ctk.CTkLabel(app, text='', font=('Arial', 12))
resultado_login.pack(pady=10)

# 4. Botão de Reset (Inicialmente oculto)
# <-- NOVO: Criamos o botão, mas não usamos .pack()
# Ele só aparece quando um resultado final é mostrado.
botao_resetar = ctk.CTkButton(app, text='Tentar Novamente', 
                              command=resetar_formulario, 
                              fg_color="#565B5E") # Cor diferente para diferenciar

# Iniciar a aplicação
app.mainloop()