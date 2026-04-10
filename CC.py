import socket
import json


client_socket = socket.socket()
try:
    client_socket.connect(('localhost', 8888)) #10.0.100.210
    print("[*] เชื่อมต่อกับ Server ระบบแนะนำหนังสำเร็จ")

  
    request_data = {
        "type": "search",
        "query": "Action",
        "user": "User_01"
    }

    
    json_message = json.dumps(request_data)
    client_socket.send(json_message.encode('utf-8'))
    print(f"[>] ส่งคำขอ: {request_data['query']}")

    
    response = client_socket.recv(1024).decode('utf-8')
    data = json.loads(response) 
    
    print(f"[<] ผลลัพธ์จาก Server: {data}")

except ConnectionRefusedError:
    print("[!] error")
finally:
    client_socket.close()
    print("[*] ปิดการเชื่อมต่อ")