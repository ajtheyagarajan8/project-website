# Traditional Way
- by applications running on servers
- one application on one server.
- operating systems didn't have capability to run multiple applications securely on a single server.
- Lots of money wasted.
- E.g. one for email, one for databases, etc.

# VM
- Allow multiple applications to run on single server by simulating both hardware and software.
- E.g. if there is a server for the application to run on each Windows, Linux and Unix, the VM server will simulate the hardware and software of each individual server in one.

# Structure of VMs:
- Server
- Hypervisor
-- Allows one machine to run multiple virtual machines. Allocates and controls sharing of machine's hardware.
-- E.g. Microsoft Hyper-V.
- Virtual Machine
-- Each virtual machine has own operating system such as Linux, Windows, etc.
- Applications.

## Drawbacks of VMs:
- consumes a lot of disk space.
- consume lot of RAM and CPU power from server, could be used for other processes.
- slow to startup.
- requires license for each operating system (more cost).

# Containers:
- Only contain the application.
- They share the host's operating system kernel.
- application that has been packaged with files, configurations and dependencies necessary for it to run.
- docker is leading software.

## Structure of Containers:
- Server/Hardware
- Operating System
- Container Engine
-- Is what unpacks container files and hands them off to operating system kernel. 

## Advantages of Containers:
- Smaller file size (only application)
- Considered light weight
- Very fast
- Ultra portable
- Consume less RAM and CPU power.

## Disadvantages of Containers:
- Containers must be packaged to work with same operating system of the server (but VM can run on any OS at once).
- If server OS crashes, the containers will go down.
