import customtkinter as ctk

# ==============================
# CONFIGURAÇÕES E CONSTANTES
# ==============================
SENHA_CORRETA_1 = "12345678"
SENHA_CORRETA_2 = "012345678"
SENHA_EXTRA_CORRETA = "abcdefgh"

ctk.set_appearance_mode('dark')


# ==============================
# FUNÇÕES DE LOGIN
# ==============================

def resetar_formulario():
    """Reseta o formulário ao estado inicial."""
    for campo in [campo_nome, campo_senha1, campo_senha2, campo_senha_extra]:
        campo.delete(0, 'end')
        campo.configure(state='normal')

    resultado_login.configure(text='')
    botao_login.configure(
        text='Login', command=validar_login_principal, state='normal')

    label_senha_extra.pack_forget()
    campo_senha_extra.pack_forget()
    botao_resetar.pack_forget()

    # Reexibe campos principais
    label_nome.pack(pady=10, before=botao_login)
    campo_nome.pack(pady=10, before=botao_login)
    label_senha1.pack(pady=10, before=botao_login)
    campo_senha1.pack(pady=10, before=botao_login)
    label_senha2.pack(pady=10, before=botao_login)
    campo_senha2.pack(pady=10, before=botao_login)


def validar_login_principal():
    """Valida as senhas principais e o nome do aluno."""
    nome = campo_nome.get().strip()
    s1 = campo_senha1.get().strip()
    s2 = campo_senha2.get().strip()

    if not nome:
        resultado_login.configure(
            text='⚠️ Digite seu nome antes de continuar.', text_color='orange')
        return

    if s1 == SENHA_CORRETA_1 and s2 == SENHA_CORRETA_2:
        resultado_login.configure(
            text=f'✅ Bem-vindo(a), {nome}!', text_color='green')
        desativar_campos_principais()
        mostrar_tela_notas(nome)
    else:
        resultado_login.configure(
            text='❌ Senhas incorretas.\nUse a senha de recuperação.', text_color='orange')
        ocultar_campos_principais()
        mostrar_campos_recuperacao()


def validar_senha_extra():
    """Valida a senha de recuperação."""
    nome = campo_nome.get().strip()
    s_extra = campo_senha_extra.get().strip()

    if not nome:
        resultado_login.configure(
            text='⚠️ Digite seu nome antes de continuar.', text_color='orange')
        return

    if s_extra == SENHA_EXTRA_CORRETA:
        resultado_login.configure(
            text=f'✅ Acesso via recuperação. Bem-vindo(a), {nome}!', text_color='green')
        mostrar_tela_notas(nome)
    else:
        resultado_login.configure(
            text='❌ Senha incorreta. Acesso negado.', text_color='red')

    campo_senha_extra.configure(state='disabled')
    botao_login.configure(state='disabled')
    botao_resetar.pack(pady=10)


def ocultar_campos_principais():
    """Esconde os campos de senha principal."""
    label_senha1.pack_forget()
    campo_senha1.pack_forget()
    label_senha2.pack_forget()
    campo_senha2.pack_forget()


def mostrar_campos_recuperacao():
    """Mostra os campos de senha extra."""
    label_senha_extra.pack(pady=10, before=botao_login)
    campo_senha_extra.pack(pady=10, before=botao_login)
    botao_login.configure(text='Validar Senha Extra',
                          command=validar_senha_extra)


def desativar_campos_principais():
    """Desativa os campos após login bem-sucedido."""
    for campo in [campo_nome, campo_senha1, campo_senha2]:
        campo.configure(state='disabled')
    botao_login.configure(state='disabled')
    botao_resetar.pack(pady=10)


# ==============================
# TELA DE NOTAS
# ==============================

def mostrar_tela_notas(nome_aluno):
    """Abre uma nova janela com as notas do aluno."""
    notas = {
        "Fundamento de Banco de Dados": 6.5,
        "Lógica Matemática": 4.5,
        "Lógica de Programação": 9.0,
        "Organização e Arquitetura de Computadores": 5.0
    }

    janela_notas = ctk.CTkToplevel(app)
    janela_notas.title(f"Boletim de {nome_aluno}")
    janela_notas.geometry("430x380")

    ctk.CTkLabel(janela_notas, text=f"📘 Boletim de {nome_aluno}", font=(
        'Arial', 18, 'bold')).pack(pady=15)

    for materia, nota in notas.items():
        cor = "green" if nota >= 6 else "red"
        ctk.CTkLabel(janela_notas, text=f"{materia}: {nota}", text_color=cor, font=(
            'Arial', 14)).pack(pady=5)

    media = sum(notas.values()) / len(notas)
    situacao = "APROVADO 🎉" if media >= 6 else "REPROVADO 😢"

    ctk.CTkLabel(janela_notas, text=f"\nMédia Geral: {media:.1f}", font=(
        'Arial', 15, 'bold')).pack(pady=5)
    ctk.CTkLabel(janela_notas, text=situacao, text_color=("green" if media >= 6 else "red"),
                 font=('Arial', 16, 'bold')).pack(pady=10)


# ==============================
# INTERFACE PRINCIPAL
# ==============================

app = ctk.CTk()
app.title('Sistema de Login APS')
app.geometry('400x550')

# --- Campo Nome do Aluno ---
label_nome = ctk.CTkLabel(app, text='Nome do Aluno')
label_nome.pack(pady=10)
campo_nome = ctk.CTkEntry(app, placeholder_text='Digite seu nome completo')
campo_nome.pack(pady=10)

# --- Campos de Senha 1 e 2 ---
label_senha1 = ctk.CTkLabel(app, text='Senha 1')
label_senha1.pack(pady=10)
campo_senha1 = ctk.CTkEntry(app, placeholder_text='Digite a Senha 1', show='*')
campo_senha1.pack(pady=10)

label_senha2 = ctk.CTkLabel(app, text='Senha 2')
label_senha2.pack(pady=10)
campo_senha2 = ctk.CTkEntry(app, placeholder_text='Digite a Senha 2', show='*')
campo_senha2.pack(pady=10)

# --- Campo de Senha Extra (Recuperação) ---
label_senha_extra = ctk.CTkLabel(app, text='Senha Extra (Recuperação)')
campo_senha_extra = ctk.CTkEntry(
    app, placeholder_text='Digite a senha de recuperação', show='*')

# --- Botão de Login ---
botao_login = ctk.CTkButton(app, text='Login', command=validar_login_principal)
botao_login.pack(pady=20)

# --- Resultado do Login ---
resultado_login = ctk.CTkLabel(app, text='', font=('Arial', 12))
resultado_login.pack(pady=10)

# --- Botão Resetar (oculto inicialmente) ---
botao_resetar = ctk.CTkButton(
    app, text='Tentar Novamente', command=resetar_formulario, fg_color="#565B5E")

# --- Inicia o programa ---
app.mainloop()
