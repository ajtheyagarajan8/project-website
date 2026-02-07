#!/bin/bash

curl -X POST https://erolls.tn.gov.in/asd/ \
     -H "Content-Type: application/x-www-form-urlencoded" \
     -d "txt_Epic=DBL6905251"


grep -F 'transfer' | curl -X POST https://www.nsw.gov.au;2