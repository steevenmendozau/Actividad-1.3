def autenticar_usuario(usuario, password):
      """Sistema de autenticación de usuarios"""
      if usuario == "admin" and password == "1234":
          return "Acceso permitido"
      return "Acceso denegado"

print(autenticar_usuario("admin", "1234"))