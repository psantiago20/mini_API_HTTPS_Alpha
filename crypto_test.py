from cryptography.fernet import Fernet
import hashlib

key = Fernet.generate_key()
cipher = Fernet(key)

mensagem = b"mensagem secreta"
token = cipher.encrypt(mensagem)

# hashing para verificar integridade
hash_original = hashlib.sha256(mensagem).hexdigest()
hash_token = hashlib.sha256(cipher.decrypt(token)).hexdigest()

print("Mensagem criptografada:", token)
print("Hash original:", hash_original)
print("Hash após descriptografia:", hash_token)
