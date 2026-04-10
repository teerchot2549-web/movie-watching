import socket
import json 


s = socket.socket()
s.bind(('localhost', 8888))#0.0.0.0
s.listen(5)
print("[LOG] Movie Server Started... Waiting for users.")

while True:
    conn, addr = s.accept()
    print(f"[LOG] User connected from: {addr}")

  
    data = conn.recv(1024).decode('utf-8')
    request = json.loads(data)
    
  
    if request['type'] == 'search':
        movie_name = request['query']
        print(f"[LOG] Searching for: {movie_name}")
        
        result = {"status": "success", "movies": ["Inception", "stranger things"]}
        
    elif request['type'] == 'vote':
        movie_id = request['movie_id']
        print(f"[LOG] Vote received for ID: {movie_id}")
        result = {"status": "voted", "message": "Thank you for voting!"}

    
    conn.send(json.dumps(result).encode('utf-8'))
    conn.close()