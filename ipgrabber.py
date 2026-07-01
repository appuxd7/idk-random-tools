import socket 
import threading

userip = input("enter ip: ")
port = int(input("enter the port to scan: "))



def scanner(ip,port) :    
   sock =  socket.socket(socket.AF_INET,socket.SOCK_STREAM)
   sock.settimeout(0.5)
   result = sock.connect_ex((ip,port))
   sock.close()
  
   if result == 0 : 
    print(f"{ip} has port {port} open.\n")  
   


for i in range(1,256) : 
 ip = userip[:userip.rfind(".")+1] + f"{i}"

 thread = threading.Thread(target=scanner, args=(ip,port))
 thread.start()
  
    
