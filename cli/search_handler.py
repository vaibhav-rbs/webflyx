from lib import search_utils
import string
from collections import defaultdict
import json
from nltk.stem import PorterStemmer

stemmer = PorterStemmer()

mappings = defaultdict(dict)
for s in string.punctuation: mappings[s] = ''
table = str.maketrans(dict(mappings))

dataloader = search_utils.LocalDataLoader()
dataloaderservice = search_utils.DataLoaderService(dataloader)
records = json.loads(dataloaderservice.load('data/movies.json'))

def clean(sentence):
    return sentence.lower().translate(table)

def process_stop_words(stopwords):
    cleaned = [clean(stopword) for stopword in stopwords]
    return cleaned

stopwords = process_stop_words(dataloaderservice.load('data/stopwords.txt').splitlines())

def search(keyword):
    results = set()
    keyword_tokens = tokenizer(clean(keyword))
    for record in records['movies']:
        title = clean(record['title'])
        for keyword in keyword_tokens:
            if keyword in title:
                results.add(record['title'])
    return list(results)


def tokenizer(sentence):
    return [stemmer.stem(word) for word in sentence.split() if  word not in stopwords ]   


