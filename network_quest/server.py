import asyncio
import json
import math

clients = {}
positions = {}
lock = asyncio.Lock()

async def send(writer, message):
    writer.write((json.dumps(message, ensure_ascii=False) + "\n").encode())
    await writer.drain()

async def broadcast(message, exclude=None):
    for name, writer in list(clients.items()):
        if name != exclude:
            try:
                await send(writer, message)
            except (ConnectionError, OSError):
                writer.close()

def valid_name(name):
    return isinstance(name, str) and 0 < len(name.strip()) <= 40

def coordinate(value):
    return type(value) in (int, float) and math.isfinite(value)

async def handle(reader, writer):
    name = None
    try:
        while True:
            raw = await reader.readline()
            if not raw:
                break
            async with lock:
                try:
                    msg = json.loads(raw)
                    if not isinstance(msg, dict):
                        raise ValueError("Очікується об'єкт")
                    kind = msg.get("type")
                    if name is None:
                        candidate = msg.get("name")
                        if kind != "join" or not valid_name(candidate) or candidate in clients:
                            raise ValueError("Некоректне або зайняте ім'я")
                        name = candidate
                        clients[name] = writer
                        positions[name] = (0, 0)
                        await send(writer, {"type": "snapshot", "positions": positions})
                        await broadcast({"type": "position", "name": name, "x": 0, "y": 0}, name)
                    elif msg.get("name") != name:
                        raise ValueError("Ім'я не відповідає сесії")
                    elif kind == "position":
                        x, y = msg.get("x"), msg.get("y")
                        if not coordinate(x) or not coordinate(y):
                            raise ValueError("Некоректні координати")
                        positions[name] = (x, y)
                        await broadcast({"type": kind, "name": name, "x": x, "y": y}, name)
                    elif kind == "chat":
                        text = msg.get("text")
                        if not isinstance(text, str) or not text.strip() or len(text) > 1000:
                            raise ValueError("Некоректний текст")
                        await broadcast({"type": kind, "name": name, "text": text}, name)
                    else:
                        raise ValueError("Невідомий тип")
                except (ValueError, TypeError, OverflowError) as error:
                    await send(writer, {"type": "error", "text": str(error)})
    except (ConnectionError, OSError, ValueError):
        pass
    finally:
        async with lock:
            if name is not None and clients.get(name) is writer:
                clients.pop(name, None)
                positions.pop(name, None)
                await broadcast({"type": "leave", "name": name})
        writer.close()
        try:
            await writer.wait_closed()
        except OSError:
            pass

async def main():
    server = await asyncio.start_server(handle, "127.0.0.1", 8765)
    print("Сервер: 127.0.0.1:8765")
    async with server:
        await server.serve_forever()

if __name__ == "__main__":
    asyncio.run(main())
