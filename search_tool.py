"""MAIN STUFF"""
import re

class Sentence():
    def __init__(self,cleaned_dict):
        self.id = cleaned_dict['ref']
        self.interlinearised_map = {k:v for k,v in cleaned_dict.items()if k!= 'ft' and k!='ref'} #mapping the dictionary from initialisation dict, getting ft and ref out because they do not align with the rest of the tags
        self.free_translation = cleaned_dict['ft']
        self.tokens = []
        self.create_tokens() 
        self.length = len(self.tokens)

    def pretty_print(self, selected_layers=None, show_ft = True):
        print(' '*120)
        print('id: ',self.id)
        if selected_layers is None:
            selected_layers = list(self.interlinearised_map.keys())
        layer_lines = {}
        for layer in selected_layers:
            layer_lines[layer] = [token.get(layer) or '' for token in self.tokens]
        num_tokens = len(self.tokens)
        col_widths = [0] * num_tokens
        for i in range(num_tokens):
            col_widths[i] = max(len(layer_lines[layer][i]) for layer in selected_layers) # Gets the length of the longest value in all layers and use it as the width of columns in pretty_print
        for layer in selected_layers:
            row = [layer.ljust(3)]  # layer name
            for i, word in enumerate(layer_lines[layer]):
                row.append(word.ljust(col_widths[i] + 1))
            print(' '.join(row))
        if show_ft:
            print("[ft]: ",self.free_translation)
        print(' '*120)
        return
        

    def create_tokens(self):
        possible_layers = [i for i in self.interlinearised_map.keys() if i != 'ref']
        num_of_tokens = len(self.interlinearised_map['tx']) #Assumes that all layers tx,mb,ge,ps have the same length.
        for i in range(num_of_tokens):
            token_layers = {}
            for layer in possible_layers:
                token_layers[layer] = self.interlinearised_map[layer][i]
            new_token = Token(token_layers)
            self.tokens.append(new_token)

    def get_layer(self,layer):
        return self.interlinearised_map.get(layer,None)

    def search(self, query:dict):
        matched_tokens =[]
        for token in self.tokens:
            if token.matches(query):
                matched_tokens.append(token)
        return matched_tokens

    def sequence_search(self, layer:str, sequence: list):
        res = []
        sequence_len = len(sequence)    
        layer_being_searched = [token.get(layer) for token in self.tokens]
        for i in range(len(layer_being_searched)- sequence_len+1):
            sliding_window = layer_being_searched[i:i+sequence_len]
            if sliding_window == sequence:
                res.append(self.tokens[i:i+sequence_len]) # Uses a sliding window to check if the sequence of tokens in the window matches the query.
        return res
  
    def backward_context_search(self, target_query, predecessor_query=None, successor_query=None):
        if predecessor_query ==None and successor_query==None:
            print('no query provided')
            return()
        res = []

        for i in range(self.length):
            if self.tokens[i].matches(target_query): #Check if the current token matches the target query
                predecessor = self.tokens[i-1] if i>0 else None #Get the previous token if it exists if not set to None
                successor = self.tokens[i+1] if i< self.length-1 else None #Get the next token if it exists if not set to None
                predecessor_matched = True if predecessor_query is None else (predecessor is not None and predecessor.matches(predecessor_query)) #Check if the predecessor token matches the predecessor query, if  no query assume that its matched
                successor_matched = True if successor_query is None else (successor is not None and successor.matches(successor_query)) #Check if the successor token matches the successor query, if  no query assume that its matched
                if predecessor_matched and successor_matched:
                    res.append([predecessor,self.tokens[i],successor])
        return res
                


class Token():
    def __init__(self,layers):
        self.layers = layers
    def get(self, layer):
        return self.layers.get(layer, None)
    def matches(self, query:dict):
        for layer,val in query.items():
            if self.get(layer) != val:
                return False
        return True
        

class Corpus():
    def __init__(self):
        self.sentences = []
        self.length = len(self.sentences)

    def load_corpus(self, path):
        with open(path, 'r', encoding='utf-8') as f:
            lines = f.readlines()
        data = []
        current_entry = {}
        current_key = None
        for line in lines:
            line = line.strip()
            if not line:
                continue  #
            match = re.match(r"\\(ref|tx|mb|ge|ps|ft)\s+(.*)", line) # trying to match the pattern \+tag+one or more whitespace+ any other text trailing
            if match:
                key, value = match.groups()
                current_key = key
                if key == "ref":
                    if current_entry:
                        data.append(current_entry)
                        current_entry = {}
                current_entry[key] = value.strip()
            elif current_key:
                current_entry[current_key] += " " + line.strip()
        if current_entry:
            data.append(current_entry)
        for entry in data:
            for key in entry:
                if key not in ['ref', 'ft']:
                    entry[key] = entry[key].split()

            sentence = Sentence(entry)
            self.sentences.append(sentence)
        self.length = len(self.sentences) # I don't really rmb what is happening here
    
    def get_by_id(self, id_query:str):
        for sentence in self.sentences:
            if sentence.id == id_query:
                return sentence 
        print("ID Not found!")
        return 
            
        
    def search(self, query: dict):
        res = []
        for sentence in self.sentences:
            if sentence.search(query):
                res.append(sentence)
        if not res:
            print('Nothing found')
        return res
    
    def sequence_search(self, layer:str, sequence: list):
        res = []
        sequence_len = len(sequence)
        for sentence in self.sentences:
            search_res = sentence.sequence_search(layer,sequence)
            if search_res:
                res.append((sentence,search_res)) # Each search result is a tuple containing the 1. sentence object where the sequence is found, 2. a nested list of tokens where the inner list contains tokens and represents the sequence that got matched
        if not res:
            print('Nothing found')
        return res
    
    def backward_context_search(self, target_query, predecessor_query = None, successor_query= None):
        res = []
        for sentence in self.sentences:
            matches = sentence.backward_context_search(target_query, predecessor_query, successor_query)
            if matches:
                res.append((sentence,matches)) # Each search result is a tuple containing the 1. sentence object where the context is found, 2. a nested list of tokens where the inner list contains tokens and represents the context that got matched
        if not res:
            print('Nothing found')
        return res





