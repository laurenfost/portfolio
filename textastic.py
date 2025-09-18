"""
textastic.py

A reusable library for text analysis and comparison
In theory, the framework should support any collection of texts
of interest (though this might require the implementation of some
custom parsers.)

"""

import sankey1
from collections import defaultdict, Counter
import random as rnd
import matplotlib.pyplot as plt
import re
import os
import numpy as np




class Textastic:

    def __init__(self):
        """ Constructor
        datakey --> (filelabel --> datavalue)
        """
        self.data = defaultdict(dict)


    def default_parser(self, filename):
        """ Parse raw text and produce
        extracted data results in the form of a dictionary. """
        with open(filename, 'r', encoding='utf-8') as file:
            text = file.read()

        # clean text, remove punctuation, make everything lowercase
        text = re.sub(r'[^\w\s]', '', text.lower())

        words = text.split()
        results = {
            'wordcount': Counter(words),
            'numwords': len(words)
        }
        return results



    def load_text(self, filename, label=None, parser=None):
        """ Register a document with the framework.
        Extract and store data to be used later by
        the visualizations """

        if parser is None:
            results = self.default_parser(filename)
        else:
            results = parser(filename)

        if label is None:
            label = filename

        for k, v in results.items():
            self.data[k][label] = v


    def load_stop_words(self, stopwords_file):
        """ Load a list of stopwords from a file. """
        with open(stopwords_file, 'r') as f:
            self.stopwords = set(f.read().splitlines())


    def preprocesser(self, filename):
        """ remove stop words """
        with open(filename, 'r', encoding='utf-8') as f:
            text = f.read()

        # Tokenize the text into words
        words = text.split()

        # Remove stop words and normalize text (lowercase)
        processed_words = [word.lower() for word in words if word.lower() not in self.stopwords]

        # Rejoin the cleaned words into a string
        cleaned_text = ' '.join(processed_words)

        return cleaned_text

    def sankey(self, k, set=None):
        """ Map each text to words using a Sankey diagram, where the thickness of the line is the number of times that
          word occurs in the text. Users can specify a particular set of words or the words can be the union of the
          k most common words across each text file (excluding stopwords)."""

        num_words = self.data['numwords']
        for label, nw in num_words.items():
            plt.bar(label, nw)
        plt.show()



    def viz2(self):
        """ Produce a single visualization with one subplot for each textfile. The subplot array dimensions should
        be able to handle 2-10 submitted documents."""
        # ex
        # plot 1:
        x = np.array([0, 1, 2, 3])
        y = np.array([3, 8, 1, 10])

        plt.subplot(1, 2, 1)
        plt.plot(x, y)

        # plot 2:
        x = np.array([0, 1, 2, 3])
        y = np.array([10, 20, 30, 40])

        plt.subplot(1, 2, 2)
        plt.plot(x, y)

        plt.show()


    def viz3(self):
        """ Any type of comparative visualization that overlays information from each text file into a single
         visualization. Make sure the visualization distinguishes the data from each text file using labels or a legend """
        pass