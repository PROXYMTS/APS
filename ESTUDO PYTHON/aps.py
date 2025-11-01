# --- Definição das senhas corretas ---
# Em um projeto real, senhas NUNCA devem ser guardadas assim no código.
# Elas devem ser "hasheadas". Mas para este exercício (APS), isso é suficiente.
SENHA_CORRETA_1 = "admin123"
SENHA_CORRETA_2 = "projetoAPS"
SENHA_EXTRA_CORRETA = "recuperacao"

print("=====================================")
print("   BEM-VINDO AO SISTEMA DE LOGIN   ")
print("=====================================")
print("Por favor, insira suas duas senhas de acesso.")

# --- 1. Pedir as senhas principais ---
senha1 = input("Digite a Senha 1: ")
senha2 = input("Digite a Senha 2: ")

# --- 2. Verificar se AMBAS estão corretas ---
# O 'and' significa que as duas condições precisam ser verdadeiras
if senha1 == SENHA_CORRETA_1 and senha2 == SENHA_CORRETA_2:
    print("\n-------------------------")
    print("ACESSO PERMITIDO!")
    print("Bem-vindo ao sistema.")
    print("-------------------------")
    
# --- 3. Se estiverem erradas, pedir a senha extra ---
else:
    print("\n----------------------------------------------------")
    print("SENHA 1 OU SENHA 2 INCORRETAS!")
    print("Iniciando protocolo de recuperação (Senha Extra)...")
    print("----------------------------------------------------")
    
    # --- Pedir a senha extra ---
    senha_extra = input("Por favor, digite a Senha Extra: ")
    
    # --- 4. Verificar a senha extra ---
    if senha_extra == SENHA_EXTRA_CORRETA:
        print("\n---------------------------------------")
        print("ACESSO PERMITIDO (via Senha Extra).")
        print("---------------------------------------")
    else:
        print("\n---------------------------------------")
        print("SENHA EXTRA INCORRETA. Acesso negado.")
        print("---------------------------------------")

print("\nFim do programa.")