def autenticar_usuario(usuario, password):
      """Sistema de autenticación con validación de credenciales"""
      if len(password) < 8:
          return "Error: la contraseña debe tener al menos 8 caracteres"
      if usuario == "admin" and password == "admin1234":
          return "Bienvenido al sistema"
      return "Credenciales incorrectas"

print(autenticar_usuario("admin", "admin1234"))