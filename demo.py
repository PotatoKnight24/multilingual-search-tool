"""DEMO"""
from multi_linear_search import Token, Sentence, Corpus

# ===LOAD CORPUS FROM LOCAL FILE===
# Create Corpus object for Text001 and load the data from Text001.txt
my_corpus = Corpus()
my_corpus.load_corpus('data/Text001.txt')
print(my_corpus.length) # Returns the number of sentences in a corpus
my_corpus.load_corpus('data/Text002.txt') # You can also load the second corpus in, appending it.
print('='*120) #separator


# ===PRETTY PRINTING===
# Pretty print sentences in rows and columns, aligning each token with its layers
my_corpus.sentences[0].pretty_print()
my_corpus.sentences[109].pretty_print()
my_corpus.sentences[2].pretty_print()
my_corpus.sentences[115].pretty_print(['tx','mb'], show_ft = False) # You can also choose the layers you want to print but by default it will be all layers
print('='*120) #separator


# ===SEARCH CORPUS LEVEL===
# Searching can be conducted on the entire corpus based on a query, returning a list of sentence objects that contain a match.
query = {'ps':'N',
         'tx':'pukɔ'}
matching_sentences = my_corpus.search(query)
print(f"{len(matching_sentences)} sentences containing tokens that match query!")
for sentence in matching_sentences:
    pass
    sentence.pretty_print()
print('\n') 


# ===SEARCH SENTENCE LEVEL===
# Searching can also be conducted on a sentence based on a similar query structure
my_sentence = my_corpus.get_by_id('Brothers.110')
my_tokens = my_sentence.search({'ps':'V'})
print(f'Tokens that have V as POS in {my_sentence.id}:')
for token in my_tokens:
    print(token.get('tx'), end=' ')
print('\n')    
print('='*120) #separator


# ===CONTEXT SEARCH CORPUS LEVEL===
# You can also search for tokens on a corpus level using a backward search, 
# say i want to find tokens with POS 'V' that has a predecessor with text 'kʰai'
# the method will return a list of tuples (id of the sentence where the occurence is found, list of tokens near your search target) 
context_search_result = my_corpus.backward_context_search(target_query={'ps':'V'},predecessor_query={'tx':'kʰai'})
# Let's verify if the query worked
print("All sentences where there is a token of POS 'V' that has a predecessor with text 'kʰai':")
for res in context_search_result:
    res[0].pretty_print()
print('\n') #separator


# we can also do it for successor search or even both
print("All sentences where there is a token of text 'ɔŋ' that has a successor with gloss 'children':")
context_search_result2 = my_corpus.backward_context_search(target_query={'tx':'ɔŋ'},successor_query={'ge':'children'})
for res in context_search_result2:
    res[0].pretty_print()
print('='*120) #separator



# ===CONTEXT SEARCH SENTENCE LEVEL===
# Context search works similarly on sentence level as well. retrieving a list of occurrences
sentence = my_corpus.get_by_id('Trip.004') # Get a sentence
# sentence.pretty_print()
context_search_result3 = sentence.backward_context_search(predecessor_query={'ge':'buy'}, target_query={'tx':'kati'},successor_query={'ps':'V'})
# Let's verify if the query worked
print("Occurence of the query in sentence 'Trip.004':")
for i in context_search_result3[0]:
    print(i.get('tx'),i.get('ge'),i.get('ps'),sep=' ')
print('='*120) #separator



# ===SEQUENCE SEARCH CORPUS LEVEL===
# You can also search for a particular sequence of tokens by the sequence they appear in in a particular layer
# For example, i could search for the corpus of all sentences containing the POS sequence, [PRT,PRO,CONJ,CONJ]
sequence_search_result = my_corpus.sequence_search(layer='ps',sequence=['PRT','PRO','CONJ','CONJ'])
# prettyprinting this out should show a sentence with this particular sequence in the POS layer
print('All occurrences of sequence PRT-PRO-CONJ-CONJ on the POS layer:')
for res in sequence_search_result:
    res[0].pretty_print() #res[0] is to access the first element in each search result tuple which is the sentence object where the sequence appears in
print('\n')


# Another sample
sequence_search_result = my_corpus.sequence_search(layer='ps',sequence=['PRO','Vmot','V'])
print('Firsy occurence of sequence PRO-Vmot-V on the POS layer')
sequence_search_result[0][0].pretty_print()



