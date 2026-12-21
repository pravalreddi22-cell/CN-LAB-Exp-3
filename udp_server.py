import socket

address = ("127.0.0.1", 12345)

with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as server:
    server.bind(address)
    print("UDP server is ready. Waiting for messages...")

    while True:
        data, client = server.recvfrom(1024)
        message = data.decode("utf-8")
        print(f"Received from {client}: {message}")

        reply = f"Received: {message}"
        server.sendto(reply.encode("utf-8"), client)
        print(f"Reply sent: {reply}")
