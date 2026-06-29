import bcrypt

print(bcrypt.hashpw("1234".encode(), salt=bcrypt.gensalt()))
