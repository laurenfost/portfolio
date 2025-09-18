

from textastic import Textastic
import textastic_parsers as tp
import pprint as pp

def main():
    api_key = "BefpZumLjT4Zf5vpT6Getg==Ixl9p6JorOaDQ6dd"

    tt = Textastic()

    stopwords = tt.load_stop_words("stopwords.txt")




    #pp.pprint(tt.data)

    #tt.compare_num_words()



if __name__ == '__main__':
    main()