import os 
os.chdir("c:/Projects/")

def numero_de_palavras(arquivo: str):
    texto = arquivo.read()
    palavras = texto.split()
    Quant = len(palavras)
    return Quant

def palavras_distintas(arquivo: str):
    texto = arquivo.read()
    texto = texto.lower()
    pontuacao = ["'", '"', ",", ".", "!", ":", ";", "#", "@", "?", "(", ")", "--"]
    for i in pontuacao:
        texto = texto.replace(i, "")   #Se no texto tiver alguns dos simbolos da variável "pontuacao", o simbolo é substituído por uma string vazia.

    palavras = texto.split()
    distintas = list()
    for palavra in palavras:             #Usando for para verificar se tem palavras iguais
        if palavra not in distintas:
            distintas.append(palavra)
    Quant = len(distintas)
    return Quant

def linhas(arquivo: str):
    Quant_Linhas = arquivo.readlines()       #função .readlines que retorna uma lista com todas linhas do texto, e a função len() para contar quantas linhas tem.
    Quant = len(Quant_Linhas)
    return Quant

def freq_palavras(arquivo: str):
    texto = arquivo.read()
    texto = texto.lower()                  #transformar as palavras do texto em minúscula
    pontuacao = ["'", '"', ",", ".", "!", ":", ";", "#", "@", "?", "(", ")", "--"]
    for i in pontuacao:
        texto = texto.replace(i, "")
    palavras = texto.split()
    dicionario = dict()
    for palavra in palavras:
        if palavra in dicionario:
            dicionario[palavra] += 1
        else:
            dicionario[palavra] = 1
    for chave in dicionario.keys():         #função .keys para retornar uma sequência de todas as chaves do dicionário
            if (dicionario[chave]) == 1:
                print("A palavra " + chave + " ocorre", dicionario[chave], "vez")
            else:
                print("A palavra " + chave + " ocorre", dicionario[chave], "vezes")

def imprimir_linha(arquivo: str):
    linhas = arquivo.readlines()
    print("Digite o número da linha desejada:")
    Nlinha = int(input())
    Nlinha = Nlinha - 1
    if Nlinha < len(linhas):
        print(linhas[Nlinha].strip())             #função .strip para tirar os espaços

def busca_palavra(arquivo: str):
    linhas = arquivo.readlines()
    print("Digite a palavra desejada:")
    buscarP = input()
    buscarP = buscarP.lower()
    for linha in linhas:
        linha1 = linha.lower()
        if buscarP in linha1.split():
            linha.find(buscarP)
            print(linha.strip())

def substituir_palavra(arquivo):
    texto = arquivo.read()
    palavra_anterior = input("Digite a palavra a ser substituída: ")
    palavra_nova = input("Digite a palavra que irá substituir a palavra anterior: ")
    novo_arquivo = input("Digite o nome do arquivo(.txt) onde serão salvos os resultados: ")
    novo_Texto = texto.replace(palavra_anterior, palavra_nova)         #trocar as palavras e salvar em um novo documento
    arquivo_novo = open(novo_arquivo,'w', encoding='utf-8-sig')    
    arquivo_novo.write(novo_Texto)
    arquivo_novo.close()
    print(novo_Texto)

def novo_livro():
    print("Digite o nome de um novo arquivo .txt")
    novo_arquivo = input()
    return novo_arquivo
def main():
    print("Qual o nome do arquivo .txt ?")
    arquivo_txt = input()
    
    while True:
        arquivo = open(arquivo_txt,"r", encoding='utf-8-sig')
        print("." * 17)
        print("MENU INTERATIVO")
        print("." * 17)
        print("1: Número de palavras")
        print("2: Número de palavras distintas")
        print("3: Número de linhas")
        print("4: Frequência das palavras")
        print("5: Imprimir uma linha específica")
        print("6: Buscar uma palavra e imprimir a linha em que aparece a primeira ocorrência da palavra")
        print("7: Substituir todas as ocorrências de uma palavra por outra")
        print("8: Abrir outro livro")
        print("9. Encerrar o programa")
        opcao = int(input("Escolha um número das opções acima: "))
        if opcao == 1:
            print(f"O documento tem {numero_de_palavras(arquivo)} palavras")
        elif opcao == 2:
            print(f"O documento tem {palavras_distintas(arquivo)} palavras distintas")
        elif opcao == 3:
            print(f"O documento tem {linhas(arquivo)} linhas")
        elif opcao == 4:
            freq_palavras(arquivo)
        elif opcao == 5:
            imprimir_linha(arquivo)
        elif opcao == 6:
            busca_palavra(arquivo)
        elif opcao == 7:
            substituir_palavra(arquivo)
        elif opcao == 8:
            arquivo_txt = novo_livro()
        elif opcao == 9:
            print("Encerrando...")
            break
    arquivo.close()
main()