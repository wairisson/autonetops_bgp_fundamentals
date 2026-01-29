from netmiko import ConnectHandler

# Definindo parâmetros em um dicionário
r1 = {
    "device_type": "cisco_ios",
    "host": "r1",
    "username": "admin",
    "password": "autonetops"
}

# Criando conexão
connection = ConnectHandler(**r1)

# Enviando comando
output = connection.send_command("show ip interface brief")
print(output)

# Encerrando conexão
connection.disconnect()
