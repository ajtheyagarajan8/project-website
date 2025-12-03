#!/bin/bash

curl -o hsc_page.html 'https://www.nsw.gov.au/education-and-training/nesa/curriculum/hsc-exam-papers/chemistry/2025'
grep -Eo 'href="[^"]+\.pdf"' hsc_page.html > pdf_links.txt



# curl -H "Content-Type: application/json" -d '{"username":"john_doe","id":123}' https://api.example.com/users

# curl -o  unsw.html 'https://www.unsw.edu.au'

# Can use curl to make post, PUT, GET requests.
# Want to use curl to get the PDFs.



