import hashlib

texto =  "Kingzaca"
cod = texto.encode('utf-8')
hash = hashlib.sha3_256(cod).hexdigest()



print(hash)