import json
import socket
import threading

def receive(sock):
    try:
        with sock.makefile("r", encoding="utf-8") as stream:
            for line in stream:
                print("\n", json.loads(line))
    except (OSError, ValueError):
        pass
    print("З'єднання закрито")

def main():
    name = input("Ім'я: ").strip()
    with socket.create_connection(("127.0.0.1", 8765)) as sock:
        def send(message):
            sock.sendall((json.dumps(message, ensure_ascii=False) + "\n").encode())
        send({"type": "join", "name": name})
        threading.Thread(target=receive, args=(sock,), daemon=True).start()
        while True:
            try:
                text = input("> ")
                if text == "/quit":
                    break
                if text.startswith("/move "):
                    _, x, y = text.split()
                    send({"type": "position", "name": name, "x": float(x), "y": float(y)})
                else:
                    send({"type": "chat", "name": name, "text": text})
            except ValueError:
                print("Формат: /move 12.5 33.8")
            except (EOFError, KeyboardInterrupt, OSError):
                break

if __name__ == "__main__":
    main()
