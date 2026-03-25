# server.py
from xmlrpc.server import SimpleXMLRPCServer

class Calculator:
    def add(self, a, b):
        return a + b
    
    def multiply(self, a, b):
        return a * b

server = SimpleXMLRPCServer(("localhost", 8000))
print("Server running on port 8000...")

# Register remote object
server.register_instance(Calculator())

server.serve_forever()