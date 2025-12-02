CPU (Central Processing Unit)

# History

Before when opening multiple programs, it gave illusion of multitasking (timesharing one core across everything)

Adding more cores to a single chip is more efficient than ramming multiple CPUs onto one computer.

- High Cost
- Heat
- Latency

e.g. M2 chip has 8 cores.

## Code

- Old code when having only one CPU core was one at a time structure.

- Now, work is sent by multiple lanes or channels.

# How CPU Cores Work
- Each CPU core is a mini processor inside larger processor
-- Reads, interprets and executes instructions.

- The faster a core can do this, the faster the program runs.

Communication delays between separate CPUs caused latency.

Engineers integrated multiple processing cores into a single CPU.
- Reduces communication delays and allows parallel work.

CPU scheduler assigns the app to one or more available cores (happens millions of times per second)

# Simultaneous Multi-Threading (Hyperthreading)
- Allows each physical core to split into two logical cores (called threads)

- Threads share the same information inside the core, but can execute two tasks at once.
-- E.g. a chef preparing multiple dishes on the same stove.

- Threads allow cores to switch between tasks more quickly.
-- e.g. threads are the hands of a core (worker).

 
