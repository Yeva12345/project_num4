import socket
import json
import xml.etree.ElementTree as ET
from solvers import MathSolvers
from statistics_module import StatisticsModule
from optimization import OptimizationModule

class CalculatorServer:
    def __init__(self, host='0.0.0.0', port=5000):
        self.host = host
        self.port = port

    def start(self):
        server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server_socket.bind((self.host, self.port))
        server_socket.listen(5)
        
        while True:
            client_socket, _ = server_socket.accept()
            try:
                self.handle_client(client_socket)
            except Exception:
                pass
            finally:
                client_socket.close()

    def handle_client(self, client_socket):
        header = client_socket.recv(1024).decode('utf-8')
        if not header:
            return
            
        header_data = json.loads(header)
        task_format = header_data.get('format')
        task_size = header_data.get('task_size')
        file_size = header_data.get('file_size')
        
        client_socket.sendall(b"OK")
        
        task_bytes = self.recv_all(client_socket, task_size)
        file_bytes = self.recv_all(client_socket, file_size) if file_size > 0 else b""
        
        payload = self.parse_task(task_bytes, task_format)
        result = self.process_task(payload, file_bytes)
        
        response_bytes = json.dumps(result).encode('utf-8')
        client_socket.sendall(response_bytes)

    def recv_all(self, sock, length):
        data = b""
        while len(data) < length:
            packet = sock.recv(length - len(data))
            if not packet:
                break
            data += packet
        return data

    def parse_task(self, task_bytes, task_format):
        if task_format == 'json':
            return json.loads(task_bytes.decode('utf-8'))
        elif task_format == 'xml':
            root = ET.fromstring(task_bytes.decode('utf-8'))
            res = {}
            for child in root:
                if len(child) == 0:
                    res[child.tag] = child.text
                else:
                    res[child.tag] = {gchild.tag: gchild.text for gchild in child}
            return res
        return {}

    def process_task(self, payload, file_bytes):
        task_type = payload.get("type")
        
        if task_type == "arithmetic":
            return {"result": MathSolvers.arithmetic(payload.get("op"), float(payload.get("a")), float(payload.get("b")))}
            
        elif task_type == "linear":
            return {"result": MathSolvers.solve_linear(float(payload.get("a")), float(payload.get("b")))}
            
        elif task_type == "quadratic":
            return {"result": MathSolvers.solve_quadratic(float(payload.get("a")), float(payload.get("b")), float(payload.get("c")))}
            
        elif task_type == "stats":
            data = StatisticsModule.parse_file_data(file_bytes)
            return StatisticsModule.calculate_stats(data)
            
        elif task_type == "least_squares":
            return OptimizationModule.least_squares(file_bytes)
            
        elif task_type == "linear_programming":
            return OptimizationModule.simplex_linear_programming(payload.get("c"), payload.get("A"), payload.get("b"))
            
        return {"error": "Unknown task type"}

if __name__ == "__main__":
    CalculatorServer().start()