
from cryptography.fernet import Fernet
import base64
import hashlib

def gerar_chave(senha):
    hash_senha = hashlib.sha256(senha.encode()).digest()
    return base64.urlsafe_b64encode(hash_senha)

print("=== CRIPTOGRAFIA PYTHON ===")

senha = input("Digite sua senha: ")
chave = gerar_chave(senha)

fernet = Fernet(chave)

print("\n1 - Criptografar")
print("2 - Descriptografar")

opcao = input("Escolha: ")

if opcao == "1":
    mensagem = input("Digite sua mensagem: ")

    criptografada = fernet.encrypt(mensagem.encode())

    print("\nMensagem criptografada:")
    print(criptografada.decode())

elif opcao == "2":
    mensagem = input("Digite o texto criptografado: ")

    try:
        descriptografada = fernet.decrypt(mensagem.encode())
        print("\nMensagem original:")
        print(descriptografada.decode())

    except Exception:
        print("Senha incorreta ou mensagem inválida!")

else:
    print("Opção inválida!")
