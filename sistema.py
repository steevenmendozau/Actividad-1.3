def autenticar_usuario(usuario, password):
      """Validación de credenciales del sistema"""
      if len(password) < 8:
          return "Error: la contraseña debe tener al menos 8 caracteres"
      if usuario == "admin" and password == "admin1234":
          return "Bienvenido al sistema"
      return "Credenciales incorrectas"

print(autenticar_usuario("admin", "admin1234"))