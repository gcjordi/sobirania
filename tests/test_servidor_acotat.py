import socket,threading,unittest
from sobirania.server import ServidorAcotat,Handler

class TestServidorAcotat(unittest.TestCase):
    def test_saturacio_i_recuperacio(self):
        s=ServidorAcotat(("127.0.0.1",0),Handler,max_connexions=1)
        t=threading.Thread(target=s.serve_forever,daemon=True);t.start()
        self.addCleanup(t.join,3);self.addCleanup(s.server_close);self.addCleanup(s.shutdown)
        # Ocupa determinísticament l'única plaça sense dependre d'una carrera entre sockets.
        s._places.acquire()
        try:
            with socket.create_connection(s.server_address,timeout=3) as c:
                self.assertIn(b"503",c.recv(1024))
        finally:s._places.release()
        with socket.create_connection(s.server_address,timeout=3) as c:
            c.sendall(b"GET /api/estat HTTP/1.0\r\n\r\n")
            self.assertIn(b"200",c.recv(1024))
