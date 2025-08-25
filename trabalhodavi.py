class livraria:
    def __init__(self, titulo, codigo, editora, categoria, ano, valor, estoque):
        self.titulo = titulo
        self.codigo = codigo
        self.editora = editora
        self.categoria = categoria
        self.ano = ano
        self.valor = valor
        self.estoque = estoque
def pular():
    for i in range(50):
        print()
    return ""
if __name__ == "__main__":
    dici = {}
    while True:
        print("\n1 - CADASTRAR NOVO LIVRO\n2 - LISTAR LIVROS\n3 - BUSCAR LIVROS POR NOME\n4 - BUSCAR LIVROS POR CATEGORIA\n5 - BUSCAR LIVROS POR PREÇO\n6 - BUSCAR POR QUANTIDADE EM ESTOQUE\n7 - VALOR TOTAL NO ESTOQUE\n8 - REMOVER LIVRO DA LISTA\n9 - ENCERRAR PROGRAMA")
        opcao = input("\nOPÇÃO SELECIONADA:").strip()
        if opcao in ["1", "2", "3", "4", "5", "6", "7", "8", "9"]:
            pular()
            if opcao == "1":
                titulo = input("TÍTULO:").capitalize()
                while True:    
                    try:
                        codigo = int(input("\nCÓDIGO:"))
                        if codigo in dici.keys():
                            print("CÓDIGO JÁ CADASTRADO!")
                        else:
                            break
                    except:
                        print("DIGITE APENAS NÚMEROS PARA O CÓDIGO!")
                editora = input("\nEDITORA:").capitalize()
                categoria = input("\nCATEGORIA:").capitalize()
                while True:
                    try:
                        ano = int(input("\nANO:"))
                        break
                    except:
                        print("\nDIGITE APENAS NÚMEROS INTEIROS PARA O ANO!")
                while True:
                    try:
                        valor = float(input("\nVALOR:"))
                        break
                    except:
                        print("\nDIGITE APENAS NÚMEROS PARA O VALOR!")
                while True:
                    try:
                        estoque = int(input("\nESTOQUE:"))
                        break
                    except:
                        print("\nDIGITE UM NÚMERO INTEIRO PARA O ESTOQUE!")
                dici[codigo] = livraria(titulo, codigo, editora, categoria, ano, valor, estoque)
            elif opcao == "2":
                pular()
                if len(dici.values()) == 0:
                    print("NENHUM LIVRO CADASTRADO!")
                else:
                    print("-- LISTA DE LIVROS --\n")
                    x = 1
                    for chave, valores in dici.items():
                        y = "-- LIVRO {} --\nTÍTULO: {}\nCÓDIGO: {}\nEDITORA: {}\nCATEGORIA: {}\nANO: {}\nVALOR: R$ {:.2f}\nESTOQUE: {} UNIDADES\nVALOR TOTAL NO ESTOQUE: R$ {:.2f}\n".format(x, valores.titulo, chave, valores.editora, valores.categoria, valores.ano, valores.valor, valores.estoque, valores.estoque * valores.valor)
                        print(y)
                        x += 1
            elif opcao == "3":
                pular()
                if len(dici.values()) == 0:
                    print("NENHUM LIVRO CADASTRADO!")
                else:
                    pergunta = input("NOME DO LIVRO:").capitalize()
                    flag = False
                    for chave, valores in dici.items():
                        if pergunta == valores.titulo:
                            flag = True
                            y = "-- LIVRO ENCONTRADO!\nTÍTULO: {}\nCÓDIGO: {}\nEDITORA: {}\nCATEGORIA: {}\nANO: {}\nVALOR: R$ {:.2f}\nESTOQUE: {} UNIDADES\nVALOR TOTAL NO ESTOQUE: R$ {:.2f}".format(valores.titulo, chave, valores.editora, valores.categoria, valores.ano, valores.valor, valores.estoque, valores.estoque * valores.valor)
                            print(y)
                        else:
                            print("LIVRO NÃO CADASTRADO!")
            elif opcao == "4":
                pular()
                if len(dici.values()) == 0:
                    print("NENHUM LIVRO CADASTRADO!")
                else:
                    pergunta = input("CATEGORIA DO LIVRO:").capitalize()
                    flag = False
                    for chave, valores in dici.items():
                        if pergunta == valores.categoria:
                            flag = True
                            y = "-- LIVRO ENCONTRADO!\nTÍTULO: {}\nCÓDIGO: {}\nEDITORA: {}\nCATEGORIA: {}\nANO: {}\nVALOR: R$ {:.2f}\nESTOQUE: {} UNIDADES\nVALOR TOTAL NO ESTOQUE: R$ {:.2f}".format(valores.titulo, chave, valores.editora, valores.categoria, valores.ano, valores.valor, valores.estoque, valores.estoque * valores.valor)
                            print(y)
                        else:
                            print("LIVRO NÃO CADASTRADO!")
            elif opcao == "5":
                pular()
                if len(dici.values()) == 0:
                    print("NENHUM LIVRO CADASTRADO!")
                else:
                    pergunta = input("VALOR DO LIVRO:").capitalize()
                    flag = False
                    for chave, valores in dici.items():
                        if pergunta == valores.valor:
                            flag = True
                            y = "-- LIVRO ENCONTRADO!\nTÍTULO: {}\nCÓDIGO: {}\nEDITORA: {}\nCATEGORIA: {}\nANO: {}\nVALOR: R$ {:.2f}\nESTOQUE: {} UNIDADES\nVALOR TOTAL NO ESTOQUE: R$ {:.2f}".format(valores.titulo, chave, valores.editora, valores.categoria, valores.ano, valores.valor, valores.estoque, valores.estoque * valores.valor)
                            print(y)
                        else:
                            print("LIVRO NÃO CADASTRADO!")
            elif opcao == "6":
                pular()
                if len(dici.values()) == 0:
                    print("NENHUM LIVRO CADASTRADO!")
                else:
                    pergunta = input("NOME DO LIVRO QUE DESEJA VER O ESTOQUE:").capitalize()
                    flag = False
                    for chave, valores in dici.items():
                        if pergunta == valores.titulo:
                            flag = True
                            y = "O LIVRO {} POSSUI {} UNIDADES EM ESTOQUE".format(pergunta, valores.estoque)
                            print(y)
                        else:
                            print("LIVRO NÃO CADASTRADO!")
            elif opcao == "7":
                pular()
                if len(dici.values()) == 0:
                    print("NENHUM LIVRO CADASTRADO!")
                else:
                    pergunta = input("NOME DO LIVRO QUE DESEJA VER O VALOR TOTAL EM ESTOQUE:").capitalize()
                    flag = False
                    for chave, valores in dici.items():
                        if pergunta == valores.titulo:
                            flag = True
                            y = "O LIVRO {} POSSUI VALOR TOTAL DE R$ {:.2f} NO ESTOQUE".format(pergunta, valores.estoque * valores.valor)
                            print(y)
                        else:
                            print("LIVRO NÃO CADASTRADO!")
            elif opcao == "8":
                pular()
                if len(dici.values()) == 0:
                    print("NENHUM LIVRO CADASTRADO!")
                else:
                    pergunta = int(input("CÓDIGO DO LIVRO QUE DESEJA REMOVER:"))
                    if pergunta not in dici.keys():
                        print("LIVRO NÃO ENCONTRADO!")
                    else:
                        flag = False
                        for chave, valor in dici.items():
                            if pergunta == valores.codigo:
                                flag = True
                                y = "LIVRO {} REMOVIDO.".format(valores.titulo)
                                print(y)
                        del dici[pergunta]
            else:
                print("PROGRAMA ENCERRADO.")
                break
        else:
            pular()
            print("OPÇÃO INVÁLIDA!")

                    

                        
                
                




                        
        

        



                    
                    