
# IP Addresses
IP address is identifier for computer/device on a network.

IPv4 address is 32 bit numeric address. x.x.x.x

each x is an octet. (ranges from 0-255).

IP address has network address and host address.

Network address is assigned to a network.
Host address is assigned to hosts within the network.

# Subnet Masks
Subnet mask is the number resembling IP address

Reveals how many bits in the IP address are used for the network address by masking the network portion of the IP address.

IP address contains both network and host addresses to allow subnetting (breaking network into smaller network) for manageability.

To do subnetting, we change the default subnet mask by borrowing some of the bits from the host portion.

e.g. 111111111.111111111.111111111.000000000
 is 1 network with 254 hosts
255.255.255.0

to 

255.255.255.128 -> 2 networks with 126 hosts.
3*11111111 + 10000000

11111111.11111111.11111111.11000000
4 networks with 62 hosts

subtract 2 (1 for broadcast address and 1 for network addres) so total usable hosts per subnet is 64 - 2 = 62 hosts.

4 subnets because 2^2 = 4.

Class A - 255.0.0.0 octet address 1-126.
Class B - 255.255.0.0 octet address 128-191.
Class C - 255.255.0.0 octet address 192-223.

CIDR - Classless Inter-Domain Routing (/ notation).

192.168.1.0 /25 means subnet masks starts with 25 '1's, done on IP address 192.168.1.0. 
