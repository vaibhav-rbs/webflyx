import pickle
import string
import json
import os
from collections import defaultdict

from nltk.stem import PorterStemmer

from lib import datarepo
class DataLoad:
    @classmethod
    def fetch(cls, args):
        dataloader = datarepo.LocalDataLoader()
        dataloaderservice = datarepo.DataLoaderService(dataloader)
        return dataloaderservice.load(args) 

class DataLoadBinary:
    @classmethod
    def fetch(cls, args):
        dataloader = datarepo.LocalDataLoaderBinary()
        dataloaderservice = datarepo.DataLoaderService(dataloader)
        return dataloaderservice.load(args)

class Preprocessor:
    def __init__(self):
        self.stemmer = PorterStemmer()
        self.records = json.loads(DataLoad.fetch('data/movies.json'))
        self.stopwords = self.process_stop_words(DataLoad.fetch('data/stopwords.txt').splitlines())

    def clean(self, text):
        text.lower()
        text = text.translate(str.maketrans("", "", string.punctuation))
        return text

    def process_stop_words(self, stopwords):
        cleaned = [self.clean(stopword) for stopword in stopwords]
        return cleaned

    def tokenize_text(self, sentence):
        return [self.stemmer.stem(self.clean(word)) for word in sentence.split() if  word not in self.stopwords ]   

class Interface:

    def search(self, keyword):
        self.p = Preprocessor()
        results = set()
        self.load_command()
        keyword_tokens = self.p.tokenize_text(self.p.clean(keyword))
        for keyword in keyword_tokens:
            docids = self.inverted_index[keyword]
        for docid in docids:
            results.add(self.docmap[docid])
        return results

    def build_command(self):
        i = InvertedIndex()
        i.build()
        docs = i.get_documents('merida')
        docs = list(docs)

    def load_command(self):
       dirname = os.path.dirname(__file__)

       index_filename = os.path.join(dirname, '../cache/index.pkl')
       docmap_filename = os.path.join(dirname, '../cache/docmap.pkl')
       self.inverted_index = DataLoadBinary.fetch(index_filename)
       self.docmap  = DataLoadBinary.fetch(docmap_filename)

class InvertedIndex:
    def __init__(self):
        self.index = defaultdict(set) # tokens : set of docid
        self.docmap  = defaultdict(dict) # docid : full document object
        self.p = Preprocessor()

    def __add_document(self, doc_id, text):
        tokens = self.p.tokenize_text(text)
        for token in tokens:
            self.index[token].add(doc_id)
            self.docmap[doc_id] = text

    def get_documents(self, term):
        return self.index[term]

    def build(self):
        for m in self.p.records['movies']:
            self.__add_document(m['id'],f"{m['title']} {m['description']}")
        self.save()

    def save(self):
       dirname = os.path.dirname(__file__)

       index_filename = os.path.join(dirname, '../cache/index.pkl')
       docmap_filename = os.path.join(dirname, '../cache/docmap.pkl')
       if not os.path.exists(index_filename) or not  os.path.exists(docmap_filename):
            with open(index_filename, 'wb') as handle:
                pickle.dump(self.index, handle, protocol=pickle.HIGHEST_PROTOCOL)

            with open(docmap_filename, 'wb') as handle:
                pickle.dump(self.docmap, handle, protocol=pickle.HIGHEST_PROTOCOL)
