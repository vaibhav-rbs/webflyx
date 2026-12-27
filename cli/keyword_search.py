import pickle
import string
import json
import os
import math

from collections import defaultdict, Counter

from nltk.stem import PorterStemmer

BM25_K1 = 1.5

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

    def __init__(self):
        self.iindex = InvertedIndex()
        self.p = Preprocessor()
        self.load_command()

    def search(self, keyword):
        results = set()
        keyword_tokens = self.p.tokenize_text(self.p.clean(keyword))
        for keyword in keyword_tokens:
            docids = self.inverted_index[keyword]
        for docid in docids:
            results.add(self.docmap[docid])
        return results

    def build_command(self):
        self.iindex.build()

    def tf_command(self, doc_id, term):
        key = (int(doc_id),term)
        freq = self.tfmap[key]
        return freq

    def idf_command(self, term):
        tokens = self.p.tokenize_text(term)
        total_doc_count = len(self.docmap)
        term_match_doc_count = len(self.inverted_index[tokens[0]]) 
        idf = math.log((total_doc_count + 1) / (term_match_doc_count + 1))
        return idf

    def bm25idf_command(self, term):
        tokens = self.p.tokenize_text(term)
        total_doc_count = len(self.docmap)
        term_match_doc_count = len(self.inverted_index[tokens[0]]) 
        bm25idf = math.log((total_doc_count - term_match_doc_count + 0.5) / (term_match_doc_count + 0.5) + 1)
        return bm25idf

    def tfidf_command(self, doc_id, term):
        return self.tf_command(doc_id, term) * self.idf_command(term)

    def get_bm25_tf(self, doc_id, term, k1=BM25_K1):
        tf = self.tf_command(doc_id, term)
        return (tf * (k1 + 1)) / (tf + k1)

    def bm25_tf_command(self, doc_id, term, k1=BM25_K1):
        tokens = self.p.tokenize_text(term)
        return self.get_bm25_tf(doc_id, tokens[0], k1=BM25_K1)

    def load_command(self):
       dirname = os.path.dirname(__file__)
       index_filename = os.path.join(dirname, '../cache/index.pkl')
       docmap_filename = os.path.join(dirname, '../cache/docmap.pkl')
       termf_filename = os.path.join(dirname, '../cache/term_frequencies.pkl')
       self.inverted_index = DataLoadBinary.fetch(index_filename)
       self.docmap  = DataLoadBinary.fetch(docmap_filename)
       self.tfmap  = DataLoadBinary.fetch(termf_filename)

class InvertedIndex:
    def __init__(self):
        self.index = defaultdict(set) # tokens : set of docid
        self.docmap  = defaultdict(dict) # docid : full document object
        self.tfmap = Counter() 
        self.p = Preprocessor()

    def __add_document(self, doc_id, text):
        tokens = self.p.tokenize_text(text)
        for token in tokens:
            self.index[token].add(doc_id)
            self.docmap[doc_id] = text
            self.tfmap[(doc_id, token)] += 1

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
       termf_filename = os.path.join(dirname, '../cache/term_frequencies.pkl')

       with open(index_filename, 'wb') as handle:
            pickle.dump(self.index, handle, protocol=pickle.HIGHEST_PROTOCOL)
       with open(docmap_filename, 'wb') as handle:
            pickle.dump(self.docmap, handle, protocol=pickle.HIGHEST_PROTOCOL)
       with open(termf_filename, 'wb') as handle:
            pickle.dump(self.tfmap, handle, protocol=pickle.HIGHEST_PROTOCOL)
