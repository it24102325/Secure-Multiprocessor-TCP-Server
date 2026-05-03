import socket

HOST = "127.0.0.1"
PORT = 50325

def send_command(sock, cmd, arg1="", arg2=""):
    payload = " ".join([x for x in [cmd, arg1, arg2] if x])
    message = f"LEN:{len(payload)}\n{payload}"
    sock.sendall(message.encode())
    response = sock.recv(4096).decode()
    return response.strip()

def main():
    token = ""

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
        try:
            client.connect((HOST, PORT))
            print("[+] Connected to server")

            while True:
                cmd = input("> ")

                if cmd.upper() == "EXIT":
                    break

                parts = cmd.split()

                if parts[0].upper() == "REGISTER":
                    print(send_command(client, "REGISTER", parts[1], parts[2]))

                elif parts[0].upper() == "LOGIN":
                    resp = send_command(client, "LOGIN", parts[1], parts[2])
                    print(resp)

                    if resp.startswith("OK"):
                        token = resp.split()[-1]

                elif parts[0].upper() == "LOGOUT":
                    print(send_command(client, "LOGOUT", token))

                else:
                    print("Invalid command")

        except Exception as e:
            print("Error:", e)

if __name__ == "__main__":
    main()
