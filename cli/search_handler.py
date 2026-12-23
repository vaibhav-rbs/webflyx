from lib import search_utils

def search(keyword):
    dataloader = search_utils.LocalDataLoader()
    dataloaderservice = search_utils.DataLoaderService(dataloader)
    records = dataloaderservice.load('data/movies.json')
    results = []
    keyword.lower()
    for record in records['movies']:
        if keyword in record['title'].lower():
            results.append(record['title'])
    return results[:5]

