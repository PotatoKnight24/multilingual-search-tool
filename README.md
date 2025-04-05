---
# MULTI LINEAR SEARCH TOOL
---
# Files uploaded
Below is an overview of the files uploaded. 
Please view the ```demo.py``` file for examples of the modules implementation and ```cli.py``` to access the tool on command line. simply run in terminal

```
python cli.py
```

no external packages need to be installed.

```
assignment-makeup-PotatoKnight24/
├── data/
│   ├── Text001.txt
│   ├── Text002.txt
├── example.txt -->
├── README --> Writeup
├── cli.py --> Command line interface for the multilinear search tool
├── demo.py --> Demo script for how to use the tool in code
├── project1.py 
├── multi_linear_search.py --> Main code containing core logic of the tool
├── LICENSE.txt
├── REQUIREMENTS_README.md --> Original README file
```


#   Requirements
From the original readme file, below are the requirements for the tool summarised. 

- **Data input:** The tool should be able to load the Bulang language from a designated data folder.

- **Data normalisation and storage:** The tool should be able to clean the raw text file into an organised data structure that captures the multiple tiers of annotation (text, gloss, POS etc)

- **Search Functionality:** Allow user queries on at least two annotation levels (e.g., text and gloss, or gloss and POS etc)

    - **Data input and Storage:** The tool should be able to load the Bulang language from a designated data folder.

    - **Forward/Backward Searching** Implement forward and backward searches (e.g., “all words with POS n preceded by a clitic”).

- **Input/Output interface:** Some way to enter queries and return results

#  Design Considerations
- Considering the search tool should be able to conduct queries on multiple tiers (corpus level, sentence level and token level), and in order to better encapsulate the operations in the background, an Object oriented design was implemented.
- This design uses classes to represent the multiple tiers where queries may be conducted, such as Corpus, Sentence and Token. This allows us to better categorise the functionalities and reuse code when an operation on one search tier needs to implemented on another tier. (eg. corpus.search(query) can just call sentence.search(query) on each sentence in its implementation)

# Implementation
## Token Class
Reprsent an individual token with various layers of information
- Attributes:
    - ```layers``` (dict): A mapping of layer names (eg. 'tx', 'ps', ) as keys and the actual corresponding strings as values

- Methods:
    - ```get(layer:str) -> str```: Pass in the layer name as parameter and get back the value of the layer as output, outputs ```None``` if layer not found.

    - ```matches(query:dict) -> bool```: Pass in a query dictionary as paramter and get back a boolean value indicating if the token matches the conditions specified in the query.

## Sentence Class
Represents a sentence which encapsulates multiple instances of ```Token``` class and their interlinearised layers
- Attributes
    - ```id``` (str): ```ref``` tag in the raw text file to identify the sentence

    - ```interlinearised_map``` (dict): A mapping of layer names (eg. 'tx', 'ps', ) as keys and the lists of strings in each layer. 
    (excluding ```ref``` and ```ft``` tags as keys, ```ref``` tags are already stored in ```id``` attribute while ```ft``` will be stored in a separate attribute since it cannot be mapped one-to-one to other layers)

    - ```free_translation```(str): The free translation of the sentence is stored here.

    - ```tokens```(list[Token]): A list of ```Token```objects created from the sentence.

    - ```length```(int): Number of tokens in the sentence (length of free translation is ignored)

 - Methods:
    - ```__init__(cleaned_dict:dict)```: Initialises a sentence object from a ```cleaned_dict``` by first modifying the input dictionary and storing it as ```self.interlinearised_map``` and then calling ```create_tokens``` on the stored dictionary and appending each ```Token``` object created to ```self.tokens```. 

    - ```create_tokens()```: Creates the ```Token``` objects for each position based on the ```self.interlinearised_map```.

    - ```pretty_print(selected_layers:list[str], show_ft:bool)```: Displays the sentence in the terminal in a nicely formatted table where tokens are all aligned. By default, all layers and free translation are all shown but can be toggled around by adding input params.

    - ```get_layer(layer:str) --> list[str]```: Retrieves a list of string values for a given layer, None if invalid layer.

    - ```search(query:dict) --> list[Token]```: Retrieves a list of tokens in the sentence that match the queryied condition, None if nothing found, a message is printed.

    - ```sequence_search(layer:str, sequence:list[str]) --> list[list[tokens]]```: Retrieves a list of tokens that matches in order, the queried sequence on the queried layer. Returns a nested list, each element in the outer list represente one occurence of the sequence, each element in the innerlist represents a token in the matched sequence.

    - ```backward_context_search(target_query: dict, predecessor_query: dict, successor_query: dict) --> list[list[tokens]]``` Conducts a context search for tokens that satisfy a target query, with optional checks on the preceding and succeeding tokens. (eg. search for tokens that have the text 'kati', that are succeeded by tokens of POS 'V', preceeded by tokens of gloss 'buy) Returns a nested list, each element in the outer list represente one occurence of the queried context, each element in the innerlist represents a token in the matched context.

## Corpus Class
Represents a corpus loaded from a raw text, itself encapsulating multiple instances of ```Sentence``` object.
- Attributes:
    - ```sentences```(list): List of ```Sentence``` objects.
    - ```length```(int): Total number of sentences in the corpus.
- Methods:
    - ```__init__()```: Initialise an empty corpus.

    - ```load_corpus(path: str)```: Loads and appends sentences from a raw text file. The file should use headers as tags on each new line ```('\ref','\tx','\mb','\ge','\ps','\ft')``` to mark the contents of each layer, using the data to construct ```Sentence``` objects and appends it to ```self.sentences```.
    - ```get_by_id(id_query: str) --> Sentence``` Retrieves a sentence by its id, None if no sentence with the id is found.
    - ```search(query:dict) --> list[Sentence]```: Retrievs all the sentences that contains the token matching the query.
    - ```sequence_search(layer:str, sequence:list[str]) --> list[tuple[Sentence, list[list[Token]]]]``` returns a list of matching results, each being a tuple containing a sentence object where the result occurs in, and a list of sequences(also a list) of tokens found. (Kind of convoluted here,see demo)
    - ```backward_context_search(target_query: dict, predecessor_query: dict, successor_query: dict) --> List[Tuple[Sentence, List[List[Token]]]]``` returns a similar list of matching results as sequence_search.

## Other Stuff
- Queries in the tool are dictionaries. for example the query dictionary ```{'ps':'N','tx':'pukɔ'}``` tries to check for tokens with POS layer as 'N' and the text layer 'pukɔ'


## Conclusion
Overall this tool provides these functions:
- **Loading and Normalizing Data**: It imports raw text files containing multiple tiers of annotations (like text, gloss, and POS), cleans the data, and organizes it into structured objects (Corpus, Sentence, and Token).

- **Multi-tier Search Capabilities**: It supports flexible searches at different levels—token, sentence, and corpus—allowing users to perform basic token queries as well as more advanced sequence and context searches (both forward and backward).

- **Output and Presentation**: The tool provides functions to neatly format and display search results, facilitating further linguistic analysis and interpretation of the data.
