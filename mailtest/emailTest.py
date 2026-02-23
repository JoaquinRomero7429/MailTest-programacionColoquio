from mailAutomation import EmailSender

# ⚙️ Datos del remitente
usuario = "juanablo7429jnpqp@gmail.com"
contraseña = "jvly dzyf ltmw eime"  # Contraseña de aplicación

# ✉️ Crear objeto y enviar
correo = EmailSender(usuario, contraseña)
correo.enviar_mail(
    destinatario="juanpablo7429jnpqp@gmail.com",
    asunto="Prueba desde Python en ProA La Falda",
    mensaje="Hola! Este es un mail de prueba enviado desde un programa en Python dia 3/11"
)
