from lib import search_utils
import string
from collections import defaultdict

mappings = defaultdict(dict)
for s in string.punctuation: mappings[s] = ''
table = str.maketrans(dict(mappings))

def search(keyword):
    dataloader = search_utils.LocalDataLoader()
    dataloaderservice = search_utils.DataLoaderService(dataloader)
    records = dataloaderservice.load('data/movies.json')
    results = []
    keyword.lower().translate(table)
    for record in records['movies']:
        if keyword in record['title'].lower().translate(table):
            results.append(record['title'])
    return results[:5]

