# Scutil
- Systems Configurations Utility
-- Helps to manage items such as modifying system names, modifying network configurations, controlling live databases, run the computer in interactive session mode.
- can also test reachability (advanced ping) using Apple's reachablity mechanism.

## System Names
- `sudo scutil --set ComputerName (Host Name / LocalHostName) "New Name"`
- scutil --get ComputerName etc.

# Network Configuration
- `scutil --nc list`
- `scutil --nc (start, stop, status) "VPN"`

# SystemConfiguration Dynamic Store (networking, DNS, interfaces)
- `scutil --list`

# Interactive "Session Mode"
- `scutil`.
-- Allows examination of configuration keys, editing values
-- Can send notifications to daemons.

# Apple Reachability
- `scutil --reachable www.apple.com`


