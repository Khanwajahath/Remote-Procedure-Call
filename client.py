# client.py
import xmlrpc.client

proxy = xmlrpc.client.ServerProxy("http://localhost:8000/")

# Remote method calls
print(proxy.add(5, 3))        # 8
print(proxy.multiply(4, 6))   # 24