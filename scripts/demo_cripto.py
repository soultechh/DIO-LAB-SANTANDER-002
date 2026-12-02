from cryptography.fernet import Fernet

# 1. Gera uma chave simétrica única
chave = Fernet.generate_key()
cifra = Fernet(chave)

# 2. Mensagem original (em bytes)
mensagem = b"Relatório financeiro fictício, dezembro de 2026"

# 3. Criptografa e descriptografa
criptografado = cifra.encrypt(mensagem)
recuperado = cifra.decrypt(criptografado)

print("Chave gerada:  ", chave.decode())
print("Criptografado: ", criptografado.decode())
print("Recuperado:    ", recuperado.decode())