import socket 

def start_server():
    host = '127.0.0.1'
    port = 65432

    server_socket = None

    try:
        #create a socket object 
        server_socket = socket.socket(
            socket.AF_INET, #IPV4 ADDRESS
            socket.SOCK_STREAM #TCP socket
        )

        #bind the socket 

        server_socket.bind((host,port))
        server_socket.listen(5)
        print("waiting for the connection")

        while True:
            #accept client connection
            conn , addr = server_socket.accept()

            print(f"connected by address {addr}")

            try:
                while True:

                    #receive the data from client 
                    data = conn.recv(1024)

                    if not data:
                        print("connection by the client")
                        break
                    print(f"received from client :{data.decode()}")

                    #send response 

                    response = "connection established "

                    conn.sendall(response.encode())
            except Exception as e:
                print(f"error occured is {e}")


            finally:
                conn.close()

    except  Exception as e:
        print(f"An error occured {e}")

    finally:
        if server_socket:
            server_socket.close()

if __name__ == "__main__":
    start_server()



