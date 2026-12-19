from cryptography.fernet import Fernet
import os

def carregar_chave():
    return open("key.key", "rb").read()

def descriptografar_arquivo(arquivo, chave):
    f = Fernet(chave)
    with open(arquivo, "rb") as file:
        dados = file.read()
        dados_descrip = f.decrypt(dados)
    with open(arquivo, "wb") as file:
        file.write(dados_descrip)

def encontrar_arquivos(dir):
    lista = []
    for raiz, _, arquivos in os.walk(dir):
        for nome in arquivos:
            caminho = os.path.join(raiz, nome)
            if nome != "test.py" and not nome.endswith(".key"):
                lista.append(caminho)
        return lista

def main():
    chave = carregar_chave()
    arquivos = encontrar_arquivos("test_files")
    for arquivo in arquivos:
        descriptografar_arquivo(arquivo, chave)
    print("Arquivos restaurados")

if __name__ == "__main__":
    main()