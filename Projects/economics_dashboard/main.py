import requests
import pandas as pd
from io import StringIO

# API endpoint parts
base_url = "https://api.data.abs.gov.au"
dataflow = "ABS,CPI,1.1.0"
data_key = "1.115486.10.50.Q"  # CPI Health, quarterly

# Build URL
url = f"{base_url}/data/{dataflow}/{data_key}"

# Query parameters
params = {
    "startPeriod": "2020-Q1",
    "endPeriod": "2023-Q4",
    "format": "csvfilewithlabels"
}

# Make request
response = requests.get(url, params=params)
response.raise_for_status()

# Read CSV into pandas
df = pd.read_csv(StringIO(response.text))

print(df.head())
