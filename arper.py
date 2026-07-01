from scapy.all import *

ip = input("enter ip to find MAC: ")

arp = ARP(pdst=ip)
ether = Ether(dst="ff:ff:ff:ff:ff:ff")

packet = ether / arp

result, noresult = srp(packet, timeout=10, verbose=0)


for sent, recieved in result:
    print(f"sent: {sent}")
    print(f"recieved: {recieved}")
