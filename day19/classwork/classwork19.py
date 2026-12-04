# import socket 

# domein = input("შეიყვანეთ დომეინი")

# ip = socket.gethostbyname(domein)

# print("DNS ჩანაწერი (IP მისამართი):", ip)





import socket

ip = "192.168.1.11"

ports = [80, 445, 53, 3000, 443, 192, 139]

for port in ports:
    client = socket.socket(
        socket.AF_INET, #IPv4
        socket.SOCK_STREAM #TCP
    )

    client.settimeout(1)

    result = client.connect_ex((ip, port))

    if result == 0:
        print(port, "Port is open")
    else:
        print(port, "Port is closed")

    client.close()