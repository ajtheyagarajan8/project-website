# Traceroute 

Traceroute finds path a data backet is taken from sender to destination

- Finds problems such as bottlenecks
- Essentially pings each intermediate router on the way to the destination.
- Also measures round trip time (RTT) that data packets took from each router and destionation

- can type in IP address or domain name.

- Large increases in RTT may mean problem with router or long distance between routers

- Asterisks mean there may be a problem with the router or the router was not configured for traceroute replies - passed on to next router

- TTL (Time to live) is a value gibven to data packets on how long they can live before they are discarded.

e.g. if traceroute is done over a maximum of 30 hops, and packets are not sent after 30 hops, the packets are then discarded

- traceroute -m allows me to specify number of hops (TTL) - preventing data packets from travelling endlessly around internet 
- traceroute -p allows me to traceroute on a port, so instead of relying on internet control messsage protocol (ICMP) it targets TCP/UDP packets sent to specific port on destination device. e.g. (80 -> HTTP & 443 -> HTTPS)

