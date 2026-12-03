import asyncio
import json
import unittest
import server

async def send(writer, msg):
    writer.write((json.dumps(msg) + "\n").encode())
    await writer.drain()

async def read(reader):
    return json.loads(await asyncio.wait_for(reader.readline(), 2))

class ProtocolTests(unittest.IsolatedAsyncioTestCase):
    async def test_protocol(self):
        srv = await asyncio.start_server(server.handle, "127.0.0.1", 0)
        port = srv.sockets[0].getsockname()[1]
        a, aw = await asyncio.open_connection("127.0.0.1", port)
        b, bw = await asyncio.open_connection("127.0.0.1", port)
        try:
            await send(aw, {"type": "join", "name": "A"})
            self.assertEqual((await read(a))["type"], "snapshot")
            await send(bw, {"type": "join", "name": "B"})
            self.assertEqual((await read(b))["type"], "snapshot")
            await read(a)
            aw.write(b"bad json\n")
            await aw.drain()
            self.assertEqual((await read(a))["type"], "error")
            await asyncio.gather(
                send(aw, {"type": "position", "name": "A", "x": 1, "y": 2}),
                send(bw, {"type": "position", "name": "B", "x": 3, "y": 4}))
            self.assertEqual((await read(a))["name"], "B")
            self.assertEqual((await read(b))["name"], "A")
            self.assertEqual(server.positions, {"A": (1, 2), "B": (3, 4)})
            bw.close()
            await bw.wait_closed()
            self.assertEqual((await read(a))["type"], "leave")
            self.assertNotIn("B", server.positions)
        finally:
            aw.close()
            bw.close()
            await aw.wait_closed()
            await bw.wait_closed()
            srv.close()
            await srv.wait_closed()
            await asyncio.sleep(0.05)

if __name__ == "__main__":
    unittest.main()
