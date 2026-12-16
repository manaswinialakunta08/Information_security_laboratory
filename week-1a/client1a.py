import socket 

def start_client():
    host = '127.0.0.1'
    port = 65432

    client_socket = None


    try:
        #create socket object 
        client_socket = socket.socket(
            socket.AF_INET,
            socket.SOCK_STREAM
        )
        #connect to server
        client_socket.connect((host,port))

        #send data
        client_socket.sendall("connected!".encode('utf-8'))


        #receive response from server 
        data = client_socket.recv(1024).decode('utf-8')

        print(f"received from server {data}")

    except Exception as e:
        print(f"An error occured {e}")

    finally:
        if client_socket:
            client_socket.close()

if __name__ == "__main__":
    start_client()