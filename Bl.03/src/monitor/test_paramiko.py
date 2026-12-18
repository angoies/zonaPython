import paramiko

cliente = paramiko.SSHClient()

try:
    cliente.load_system_host_keys()
    cliente.connect(
        hostname="192.168.56.101",
        port=22,
        username="usuario",
        timeout=5,
        banner_timeout=5,
        auth_timeout=5,
        channel_timeout=5,
    )

    stdin, stdout, stderr = cliente.exec_command("uname -a", timeout=10)
    stdin.close()

    salida = stdout.read().decode("utf-8", errors="replace").strip()
    error = stderr.read().decode("utf-8", errors="replace").strip()
    codigo = stdout.channel.recv_exit_status()

    if codigo == 0:
        print(salida)
    else:
        print(f"Error de ejecución ({codigo}): {error}")
finally:
    cliente.close()