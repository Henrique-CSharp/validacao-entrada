def validar_entrada():
    
    print("BEM-VINDO AO SISTEMA")
    print("-" * 50)

    tentativa = 5
    senhaCorreta = False

    while tentativa >= 0 and senhaCorreta == False:
    
        senha = input(f"Entre com a senha do sistema. (Tentativas: {tentativa})\n")
        if senha == "1234":
            senhaCorreta = True
        else:    
            print("Tente novamente.")
            tentativa = tentativa - 1
   
   
    if senha != "1234":
        print("Acesso negado. Tente novamente mais tarde.") 
    else:
        print("Acesso liberado.")

validar_entrada()