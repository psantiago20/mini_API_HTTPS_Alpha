from Crypto.PublicKey import RSA

key = RSA.generate(2048)
private = key.export_key()
public = key.publickey().export_key()

print("Chave privada:")
print(private.decode())

print("\nChave pública:")
print(public.decode())
