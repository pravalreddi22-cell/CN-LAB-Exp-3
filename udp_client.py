import socket

address = ("127.0.0.1", 12345)

with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as client:
    client.settimeout(3)

    while True:
        message = input("Enter a message (exit to quit): ").strip()
        if message.lower() == "exit":
            break

        client.sendto(message.encode("utf-8"), address)
        try:
            reply, _ = client.recvfrom(4096)
            print("Server response:", reply.decode("utf-8"))
        except socket.timeout:
            print("No reply. Check that the server is running.")
