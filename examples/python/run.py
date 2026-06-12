"""
stepstone-jobs-scraper — Python example.

    pip install apify-client
    export APIFY_TOKEN=...        # https://console.apify.com/account/integrations
    python run.py

Docs: https://apify.com/bovi/stepstone-jobs-scraper
"""
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])

run_input = {   'searchKeywords': ['Software Engineer', 'Marketing Manager'],
    'location': 'Berlin',
    'maxItems': 100,
    'maxPages': 5,
    'proxyConfiguration': {   'useApifyProxy': True,
                              'apifyProxyGroups': ['RESIDENTIAL'],
                              'apifyProxyCountry': 'DE'}}

run = client.actor("bovi/stepstone-jobs-scraper").call(run_input=run_input)

for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
