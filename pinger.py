import threading 
import subprocess

userip = input("enter the ip: ")


def scan(ip) :

 result = subprocess.run(
     ['ping', '-c', '1', '-W', '0.7', ip],
     stdout=subprocess.DEVNULL,
     stderr=subprocess.DEVNULL
 )


 if result.returncode == 0 :
  print(f"{ip} is active")


for i in range(1,256) :
 ip = userip[:userip.rfind(".") +1] + f"{i}"

 thread = threading.Thread(target=scan, args=(ip,))
 thread.start()

 
