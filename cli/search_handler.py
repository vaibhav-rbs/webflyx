from lib import search_utils
import string
from collections import defaultdict
import json
from nltk.stem import PorterStemmer

class DataLoad:
    @classmethod
    def fetch(cls, args):
        dataloader = search_utils.LocalDataLoader()
        dataloaderservice = search_utils.DataLoaderService(dataloader)
        return dataloaderservice.load(args) 

class Preprocessor:
    def __init__(self):
        self.stemmer = PorterStemmer()
        mappings = defaultdict(dict)
        self.table = str.maketrans(dict(mappings))
        for s in string.punctuation: mappings[s] = ''
        self.records = json.loads(DataLoad.fetch('data/movies.json'))
        self.stopwords = self.process_stop_words(DataLoad.fetch('data/stopwords.txt').splitlines())

    def clean(self, sentence):
        return sentence.lower().translate(self.table)

    def process_stop_words(self, stopwords):
        cleaned = [self.clean(stopword) for stopword in stopwords]
        return cleaned


    def search(self, keyword):
        results = set()
        keyword_tokens = self.tokenizer(self.clean(keyword))
        for record in self.records['movies']:
            title = self.clean(record['title'])
            for keyword in keyword_tokens:
                if keyword in title:
                    results.add(record['title'])
        return list(results)

    def tokenizer(self, sentence):
        return [self.stemmer.stem(word) for word in sentence.split() if  word not in self.stopwords ]   
    

