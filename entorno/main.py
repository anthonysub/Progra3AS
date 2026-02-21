from services.usuario_service import UsuarioService


def main():
    service = UsuarioService()

    service.crear_usuario("Max")
    service.crear_usuario("Ana")

    usuarios = service.obtener_usuarios()

    for usuario in usuarios:
        print(usuario.nombre)


if __name__ == "__main__":
    main()
