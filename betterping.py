from concurrent.futures import ThreadPoolExecutor
import subprocess
import socket

print("IP flapper V1\n")
ip = input("enter first two digits of ip (192.168): ")
choice = input("do you want to scan a single port? (0,1) : ")
if choice == "0" : 

    def scan(useip):
        result = subprocess.run(
            ['ping', '-c', '1', '-W', '1', useip],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )
        if result.returncode == 0:
            print(f"{useip} is active")

    with ThreadPoolExecutor(max_workers=100) as executor:
        for i in range(1, 256):
            for u in range(1, 256):
                useip = f"{ip}.{i}.{u}"
                executor.submit(scan, useip)


else :
    port = int(input("enter port to scan : "))
    def portscan(useip) : 
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)
        result = sock.connect_ex((useip,port))

        if result == 0 :
            print(f"{useip} has {port} open")
        sock.close()

    with ThreadPoolExecutor(max_workers=100) as executor:
        for i in range(1, 256):
            for u in range(1, 256):
                useip = f"{ip}.{i}.{u}"
                executor.submit(portscan, useip)
            
        
    
    
