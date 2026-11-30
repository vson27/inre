import re


D1=" machine learning improves medical image analysis"
D2="deep learning improves medical diagnosis"
D3="machine learning and deep learning are used in diagnosis"
D4="medical image analysis uses convolutional networks"
D5="deep learning models analyze medical images"
D6= " machine learning models improve image classification"

stop_words = {"a", "an", "the", "and", "are", "used", "in", "uses", "as", "is", "it", "on", "of", "or", "for"}


documents = {}

'''for i in ("D1","D2"):
    with open(f"{i}.txt", "r", encoding="utf-8") as file:
        text = file.read()'''
i=1
for text in (D1,D2,D3,D4,D5,D6):
    tokens = re.findall(r'\b[a-zA-Z]+\b', text) #ignores punctuations and extracts words.
    tokens = [token.lower() for token in tokens]
    tokens = [token for token in tokens if token not in stop_words]
    documents[f"D{i}"] = tokens

    print(f"\nD{i} Tokens after preprocessing:")
    print(tokens)
    i+=1


vocabulary = sorted(set(term for doc in documents for term in doc))

print("\nVocabulary:")
print(vocabulary)

matrix = []

for term in vocabulary:
    row = []

    for doc in documents:
        if term in doc:
            row.append(1)
        else:
            row.append(0)

    matrix.append(row)

print("\nTerm-Document Incidence Matrix:")
print(f"{'Term':<20} D1  D2  D3  D4  D5  D6")

for i, term in enumerate(vocabulary):
    print(f"{term:<20} {matrix[i][0]:<3} {matrix[i][1]:<3} {matrix[i][2]:<3} {matrix[i][3]:<3} {matrix[i][4]:<3} {matrix[i][5]:<3}")


inverted_index = {}

for doc_id, tokens in documents.items():
    unique_terms = set(tokens)

    for term in unique_terms:
        if term not in inverted_index:
            inverted_index[term] = []

        inverted_index[term].append(doc_id)

for term in inverted_index:
    inverted_index[term].sort()

print("\nInverted Index")
print(f"{'Term':<20} {'Postings List':<40} {'Doc Freq'}")

for term in sorted(inverted_index):
    postings = inverted_index[term]
    document_frequency = len(postings)

    print(f"{term:<20} {str(postings):<40} {document_frequency}")


def boolean_or(postings1, postings2):
    result = []

    i = 0
    j = 0

    while i < len(postings1) and j < len(postings2):

        if postings1[i] == postings2[j]:
            result.append(postings1[i])
            i += 1
            j += 1

        elif postings1[i] < postings2[j]:
            result.append(postings1[i])
            i += 1

        else:
            result.append(postings2[j])
            j += 1

    while i < len(postings1):
        result.append(postings1[i])
        i += 1

    while j < len(postings2):
        result.append(postings2[j])
        j += 1

    return result

for term in sorted(inverted_index):
    postings = inverted_index[term]
    document_frequency = len(postings)

    print(f"{term:<20} {str(postings):<40} {document_frequency}")

global_postings=[]

terms=input("Enter the terms separated by spaces: ").split()
terms.sort(key=lambda term: len(inverted_index.get(term, [])))

result=[]

for term in terms:
    if term not in inverted_index:
        print(f"\nTerm '{term}' not found in inverted index.")
        
    else:
        postings = inverted_index[term]
        result = boolean_or(postings, global_postings)

        print(f"\nCurrent Postings: {global_postings}")
        print(f"Posting list for '{term}': {postings}")
        global_postings=result


if result:
    print(f"\n\nDocuments containing Union of the terms: {terms} ---> ", result)
else:
    print("No document contains all terms.")


def boolean_and(postings1, postings2):
    result = []

    i = 0
    j = 0

    while i < len(postings1) and j < len(postings2):

        if postings1[i] == postings2[j]:
            result.append(postings1[i])
            i += 1
            j += 1

        elif postings1[i] < postings2[j]:
            i += 1

        else:
            j += 1

    return result

for term in sorted(inverted_index):
    postings = inverted_index[term]
    document_frequency = len(postings)

    print(f"{term:<20} {str(postings):<40} {document_frequency}")

global_postings=['D1','D2','D3','D4','D5','D6']

terms=input("Enter the terms separated by spaces: ").split()
terms.sort(key=lambda term: len(inverted_index.get(term, [])))

for term in terms:
    if term not in inverted_index:
        print(f"\nTerm '{term}' not found in inverted index.")
        result=[]
        break
        
    else:
        postings = inverted_index[term]
        result = boolean_and(postings, global_postings)

        print(f"\nCurrent Postings: {global_postings}")
        print(f"Posting list for '{term}': {postings}")
        global_postings=result


if result:
    print(f"\n\nDocuments containing the terms: {terms} ---> ", result)
else:
    print("No document contains all terms.")
























def boolean_difference(postings1, postings2):
    result = []

    i = 0
    j = 0

    while i < len(postings1) and j < len(postings2):

        if postings1[i] == postings2[j]:
            i += 1
            j += 1

        elif postings1[i] < postings2[j]:
            result.append(postings1[i])
            i += 1

        else:
            j += 1

    while i < len(postings1):
        result.append(postings1[i])
        i += 1

    return result


while True:
    terms = input("\nEnter the terms separated by spaces: ").split()

    if len(terms) != 2:
        print("Only enter 2 terms\n")
        continue

    break


if terms[0] not in inverted_index:
    print(f"\nTerm '{terms[0]}' not found in inverted index.")
    result = []

elif terms[1] not in inverted_index:
    print(f"\nTerm '{terms[1]}' not found in inverted index.")
    print(f"\nPosting list for '{terms[0]}': {postings1}")
    result = inverted_index[terms[0]]

else:
    postings1 = inverted_index[terms[0]]
    postings2 = inverted_index[terms[1]]

    print(f"\nPosting list for '{terms[0]}': {postings1}")
    print(f"Posting list for '{terms[1]}': {postings2}")

    result = boolean_difference(postings1, postings2)


if result:
    print(f"\n\nDocuments containing {terms[0]} AND NOT {terms[1]} --->", result)
else:
    print("No document matches the condition.")























n = int(input("Enter number of terms: "))

postings = {}

for _ in range(n):
    term = input("\nEnter term: ").lower()

    df = len(inverted_index[term])

    documents = inverted_index[term]

    postings[term] = {
        "df": df,
        "list": documents
    }


terms = sorted(postings, key=lambda term: postings[term]["df"])

print(postings)


print("\nOptimized order:")

for term in terms:
    print(f"{term} -> {postings[term]['df']}")


result = postings[terms[0]]["list"]

print(f"\nInitial result: {result}")

for term in terms[1:]:
    result = boolean_and(result, postings[term]["list"])

    print(f"After AND with {term}: {result}")


print("\nFinal Result:")
print(result)
























import math 

P1 = [2, 4, 8, 16, 32, 64, 128, 256]
P2 = [4, 8, 16, 20, 32, 64, 100, 128, 200, 256]


def standard_intersection(P1, P2):
    result = []

    i = 0
    j = 0
    comparisons = 0

    while i < len(P1) and j < len(P2):

        comparisons += 1

        if P1[i] == P2[j]:
            result.append(P1[i])
            i += 1
            j += 1

        elif P1[i] < P2[j]:
            i += 1

        else:
            j += 1

    return result, comparisons


result, comparisons = standard_intersection(P1, P2)

print("Standard Intersection:")
print("Result:", result)
print("Comparisons:", comparisons)

def skip (P1, P2):
    skip1=int(math.sqrt(len(P1)))
    skip2=int(math.sqrt(len(P2)))
    result = []

    i = 0
    j = 0
    comparisons = 0

    while i < len(P1) and j < len(P2):

        comparisons += 1

        if P1[i] == P2[j]:
            result.append(P1[i])
            i += 1
            j += 1

        elif P1[i] < P2[j]:
            if i+skip1<len(P1) and P1[i+skip1] <=P2[j]:
                i += skip1
            else:
                i+=1

        else:
            if j+skip2<len(P2) and P2[j+skip2] <=P1[i]:
                j += skip2
            else:
                j += 1

    return result, comparisons


result, comparisons = skip(P1, P2)

print("Skip Intersection:")
print("Result:", result)
print("Comparisons:", comparisons)























# Create skip pointers
def create_skips(postings):
    skip_length = int(math.sqrt(len(postings)))
    skips = {}

    for i in range(0, len(postings), skip_length):
        skip_to = i + skip_length

        if skip_to < len(postings):
            skips[i] = skip_to

    return skips


# Intersection using skip pointers
def skip_intersection(postings1, postings2):
    result = []

    skips1 = create_skips(postings1)
    skips2 = create_skips(postings2)

    i = 0
    j = 0
    comparisons = 0

    while i < len(postings1) and j < len(postings2):
        comparisons += 1

        if postings1[i] == postings2[j]:
            result.append(postings1[i])
            i += 1
            j += 1

        elif postings1[i] < postings2[j]:

            if i in skips1 and postings1[skips1[i]] <= postings2[j]:
                i = skips1[i]
            else:
                i += 1

        else:

            if j in skips2 and postings2[skips2[j]] <= postings1[i]:
                j = skips2[j]
            else:
                j += 1

    return result, comparisons

# Skip-pointer intersection
result2, comparisons2 = skip_intersection(P1, P2)

print("\nSkip Pointers:")
print("Intersection:", result2)
print("Comparisons:", comparisons2)























documents = {
    "D1": "information retrieval is an important field",
    "D2": "information retrieval system improves search",
    "D3": "retrieval system optimization improves performance",
    "D4": "information system provides efficient retrieval",
    "D5": "information retrieval system optimization"
}


biword_index = {}

for doc_id, text in documents.items():
    words = text.split()

    for i in range(len(words) - 1):
        biword = words[i] + " " + words[i + 1]

        if biword not in biword_index:
            biword_index[biword] = []

        if doc_id not in biword_index[biword]:
            biword_index[biword].append(doc_id)


# Display Biword Index

print("Biword Index:")
for biword in sorted(biword_index):
    print(f"{biword:<40} {biword_index[biword]}")


# 2, 3 and 4. Process Phrase Queries

queries = [
    "information retrieval",
    "retrieval system",
    "system optimization",
    "information retrieval system"
]


for query in queries:

    words = query.split()

    # Convert phrase into biwords
    biwords = []

    for i in range(len(words) - 1):
        biwords.append(words[i] + " " + words[i + 1])

    print(f"\nQuery: \"{query}\"")
    print("Biwords:", biwords)

    # Retrieve postings for each biword
    postings = []

    for biword in biwords:
        if biword in biword_index:
            postings.append(biword_index[biword])
        else:
            postings.append([])

    print("Postings:", postings)

    # Find documents containing all biwords
    if postings:
        matching_documents = set(postings[0])

        for posting in postings[1:]:
            matching_documents = matching_documents.intersection(posting)

        matching_documents = sorted(matching_documents)
    else: 
        matching_documents = []

    print("Matching Documents:", matching_documents)












!pip install nltk












import re
import nltk
from nltk.stem import PorterStemmer, WordNetLemmatizer

# Download required NLTK data
nltk.download('wordnet')
nltk.download('omw-1.4')

documents = {
    "D1": "The students are studying information retrieval techniques.",
    "D2": "Students studied different retrieval techniques for searching information.",
    "D3": "The system retrieves relevant documents and provides better results.",
    "D4": "Searching and retrieving documents are important tasks in information retrieval."
}

stop_words = {"the", "are", "is", "and", "for", "in", "of", "to", "a"}

stemmer = PorterStemmer()
lemmatizer = WordNetLemmatizer()


def preprocess(text):
    
    # 1. Tokenization
    tokens = re.findall(r'\b[a-zA-Z]+\b', text.lower())

    # 2. Stop-word removal
    filtered_tokens = [
        word for word in tokens
        if word not in stop_words
    ]

    # 3. Stemming
    stemmed_tokens = [
        stemmer.stem(word)
        for word in filtered_tokens
    ]

    # 4. Lemmatization
    lemmatized_tokens = [
        lemmatizer.lemmatize(word)
        for word in filtered_tokens
    ]

    return tokens, filtered_tokens, stemmed_tokens, lemmatized_tokens


# Process each document

for doc_id, text in documents.items():

    tokens, filtered, stemmed, lemmatized = preprocess(text)

    print(f"\n{'=' * 60}")
    print(doc_id)

    print("\nOriginal text:")
    print(text)

    print("\nTokens:")
    print(tokens)

    print("\nTokens after stop-word removal:")
    print(filtered)

    print("\nStemmed tokens:")
    print(stemmed)

    print("\nLemmatized tokens:")
    print(lemmatized)


# Comparison of specific words

words = [
    "studying",
    "studied",
    "searching",
    "retrieves",
    "retrieving",
    "documents"
]

print(f"\n{'=' * 60}")
print("Stemming vs Lemmatization")
print(f"{'Word':<15}{'Stem':<15}{'Lemma':<15}")

for word in words:
    stem = stemmer.stem(word)
    lemma = lemmatizer.lemmatize(word)

    print(f"{word:<15}{stem:<15}{lemma:<15}")


# User query preprocessing

def preprocess_query():
    
    query = input("\nEnter your query: ")

    tokens, filtered, stemmed, lemmatized = preprocess(query)

    print("\nOriginal query:")
    print(query)

    print("\nTokens:")
    print(tokens)

    print("\nTokens after stop-word removal:")
    print(filtered)

    print("\nStemmed tokens:")
    print(stemmed)

    print("\nLemmatized tokens:")
    print(lemmatized)


preprocess_query()

























import re

documents = {
    "D1": "Information retrieval is an important field of computer science and helps users find relevant information.",
    "D2": "Information retrieval systems are widely used in modern search engines to retrieve relevant documents.",
    "D3": "Computer science includes machine learning, artificial intelligence, data mining, and database systems.",
    "D4": "Search engines use information retrieval techniques to provide relevant results to users.",
    "D5": "Natural language processing deals with understanding and generating human language.",
    "D6": "Machine learning algorithms can be used for classification and prediction tasks.",
    "D7": "Information retrieval techniques are important for searching large collections of digital documents.",
    "D8": "Computer vision focuses on understanding images and videos using computational techniques.",
    "D9": "Data mining discovers useful patterns and knowledge from large datasets.",
    "D10": "Information retrieval is widely used in search engines, digital libraries, and document management systems."
}


# Construct positional inverted index

positional_index = {}

for doc_id, text in documents.items():

    tokens = re.findall(r'\b[a-zA-Z]+\b', text.lower())

    for position, term in enumerate(tokens, start=1):

        if term not in positional_index:
            positional_index[term] = {}

        if doc_id not in positional_index[term]:
            positional_index[term][doc_id] = []

        positional_index[term][doc_id].append(position)


# Display positional index

print("POSITIONAL INVERTED INDEX\n")

for term in sorted(positional_index):
    print(f"{term:<20} {positional_index[term]}")


# Phrase query

query = "information retrieval"

query_terms = re.findall(r'\b[a-zA-Z]+\b', query.lower())

term1 = query_terms[0]
term2 = query_terms[1]

print(f"\n\nPhrase Query: \"{query}\"")

matching_documents = []

if term1 in positional_index and term2 in positional_index:

    # Documents containing both terms
    common_documents = (
        positional_index[term1].keys()
        & positional_index[term2].keys()
    )

    for doc_id in common_documents:

        positions1 = positional_index[term1][doc_id]
        positions2 = positional_index[term2][doc_id]

        # Check whether term2 occurs immediately after term1
        for position in positions1:

            if position + 1 in positions2:
                matching_documents.append(doc_id)
                break


print("Matching Documents:", matching_documents)
























import re
from bisect import bisect_left


documents = {
    1: "information retrieval systems process large collections of documents",
    2: "information processing techniques are used in computer systems",
    3: "machine learning improves information retrieval",
    4: "computer vision and machine learning are important research areas",
    5: "efficient retrieval systems support fast searching"
}


# =========================================================
# 1. INVERTED INDEX / TERM DICTIONARY
# =========================================================

inverted_index = {}

for doc_id, text in documents.items():

    terms = re.findall(r'\b[a-zA-Z]+\b', text.lower())

    for term in terms:

        if term not in inverted_index:
            inverted_index[term] = []

        if doc_id not in inverted_index[term]:
            inverted_index[term].append(doc_id)


term_dictionary = sorted(inverted_index.keys())

print("TERM DICTIONARY")
print(term_dictionary)


# =========================================================
# 2. PREFIX SEARCH: comp*
# =========================================================

def prefix_search(prefix):

    prefix = prefix.lower()

    start = bisect_left(term_dictionary, prefix)

    matching_terms = []

    for i in range(start, len(term_dictionary)):

        term = term_dictionary[i]

        if term.startswith(prefix):
            matching_terms.append(term)
        else:
            break

    return matching_terms


# =========================================================
# 3. SUFFIX SEARCH: *ing
# =========================================================

def suffix_search(suffix):

    suffix = suffix.lower()

    matching_terms = []

    for term in term_dictionary:

        if term.endswith(suffix):
            matching_terms.append(term)

    return matching_terms


# =========================================================
# 4. PERMUTERM INDEX
# =========================================================

permuterm_index = {}

for term in term_dictionary:

    word = term + "$"

    for i in range(len(word)):

        rotation = word[i:] + word[:i]

        if rotation not in permuterm_index:
            permuterm_index[rotation] = []

        permuterm_index[rotation].append(term)


# =========================================================
# 5. MIDDLE WILDCARD USING PERMUTERM INDEX
# =========================================================

def permuterm_search(query):

    query = query.lower()

    # Split query around *
    left, right = query.split("*")

    # Convert:
    # comp*er
    #
    # into:
    # er$comp*

    rotated_query = right + "$" + left + "*"

    matching_terms = set()

    for rotation, terms in permuterm_index.items():

        if rotation.startswith(rotated_query[:-1]):
            matching_terms.update(terms)

    return sorted(matching_terms)


# =========================================================
# 6. GET DOCUMENTS FOR MATCHING TERMS
# =========================================================

def get_documents(matching_terms):

    result = set()

    for term in matching_terms:

        result.update(inverted_index[term])

    return sorted(result)


# =========================================================
# 7. TEST QUERIES
# =========================================================

print("\nPREFIX QUERY")
query = "comp*"

terms = prefix_search(query[:-1])

print("Query:", query)
print("Matching terms:", terms)
print("Documents:", get_documents(terms))


print("\nSUFFIX QUERY")
query = "*ing"

terms = suffix_search(query[1:])

print("Query:", query)
print("Matching terms:", terms)
print("Documents:", get_documents(terms))


print("\nMIDDLE WILDCARD QUERY")
query = "comp*er"

terms = permuterm_search(query)

print("Query:", query)
print("Matching terms:", terms)
print("Documents:", get_documents(terms))
























# ==========================================
# Q1: Construct an Inverted Index
# ==========================================

documents = {
    "D1": "information retrieval is useful",
    "D2": "information retrieval uses an index",
    "D3": "retrieval systems are useful"
}

# Inverted index: term -> list of document IDs
inverted_index = {}

for doc_id, text in documents.items():

    # Tokenization and case folding
    terms = text.lower().split()

    for term in terms:
        if term not in inverted_index:
            inverted_index[term] = []

        # Avoid duplicate document IDs
        if doc_id not in inverted_index[term]:
            inverted_index[term].append(doc_id)

# Display term, postings list and DF
for term in sorted(inverted_index):
    print(f"{term:<12} -> {inverted_index[term]}    DF = {len(inverted_index[term])}")
























# ==========================================
# Q2: Permuterm Index
# ==========================================

documents = {
    "D1": "digital libraries provide efficient access to research resources",
    "D2": "researchers use computational methods for analyzing large datasets",
    "D3": "digital systems support automatic document processing",
    "D4": "computational evidence improves information analysis",
    "D5": "library management systems organize digital documents"
}


# ==========================================
# 1. Construct vocabulary
# ==========================================

vocabulary = []

for text in documents.values():
    for word in text.lower().split():

        if word not in vocabulary:
            vocabulary.append(word)

vocabulary.sort()


# ==========================================
# 3. Construct Permuterm Index
# ==========================================

permuterm_index = []

for term in vocabulary:

    word = term + "$"

    for i in range(len(word)):

        rotation = word[i:] + word[:i]

        permuterm_index.append((rotation, term))


# Sort the Permuterm Index
permuterm_index.sort()


# Display index
for rotation, term in permuterm_index:
    print(f"{rotation:<25} -> {term}")


























# ==========================================
# Q2: Permuterm Wildcard Query Processing
# ==========================================

documents = {
    "D1": "digital libraries provide efficient access to research resources",
    "D2": "researchers use computational methods for analyzing large datasets",
    "D3": "digital systems support automatic document processing",
    "D4": "computational evidence improves information analysis",
    "D5": "library management systems organize digital documents"
}


# ==========================================
# 1. Construct Vocabulary
# ==========================================

vocabulary = []

for text in documents.values():

    terms = text.lower().split()

    for term in terms:

        if term not in vocabulary:
            vocabulary.append(term)

vocabulary.sort()


# ==========================================
# 2. Construct Inverted Index
# ==========================================

inverted_index = {}

for doc_id, text in documents.items():

    terms = text.lower().split()

    for term in terms:

        if term not in inverted_index:
            inverted_index[term] = []

        if doc_id not in inverted_index[term]:
            inverted_index[term].append(doc_id)


# ==========================================
# 3. Construct Permuterm Index
# ==========================================

permuterm_index = []

for term in vocabulary:

    word = term + "$"

    for i in range(len(word)):

        rotation = word[i:] + word[:i]

        permuterm_index.append((rotation, term))


# Sort rotations
permuterm_index.sort()


# ==========================================
# 4. Transform Wildcard Query
# ==========================================

def transform_query(query):

    query = query.lower()

    # Add $
    query = query + "$"

    # Find position of *
    star_position = query.index("*")

    # Rotate until * is at the end
    transformed = query[star_position + 1:] + query[:star_position]

    # Remove * from the end
    transformed = transformed[:-1]

    return transformed


# ==========================================
# 5. Search Permuterm Index
# ==========================================

def wildcard_search(query):

    transformed = transform_query(query)

    matching_terms = []

    # Search through sorted Permuterm Index
    for rotation, term in permuterm_index:

        # Compare prefix manually
        if rotation[:len(transformed)] == transformed:

            if term not in matching_terms:
                matching_terms.append(term)

    return transformed, matching_terms


# ==========================================
# 6. Display Results
# ==========================================

queries = [
    "digital*",
    "*ing",
    "comp*al",
    "docu*ent",
    "auto*ic"
]

for query in queries:

    transformed, terms = wildcard_search(query)

    print("\nQuery:", query)
    print("Transformed Permuterm query:", transformed)

    if len(terms) == 0:

        print("Matching vocabulary terms: No matching term")
        print("Corresponding document IDs: None")

    else:

        print("Matching vocabulary terms:", terms)

        doc_ids = []

        for term in terms:

            for doc_id in inverted_index[term]:

                if doc_id not in doc_ids:
                    doc_ids.append(doc_id)

        print("Corresponding document IDs:", doc_ids)


















import re
from bisect import bisect_left
import math


# ============================================================
# DOCUMENT COLLECTION
# ============================================================

documents = {
    "D1": "computer computing computation complete running learning processing retrieving",
    "D2": "compiler compter learning processing",
    "D3": "computer networks retrieving documents",
    "D4": "machine learning improves computer vision",
    "D5": "document processing running applications"
}


# ============================================================
# 1. BUILD INVERTED INDEX
#    term -> list of document IDs
# ============================================================

inverted_index = {}

for doc_id, text in documents.items():

    # Tokenization + lowercase
    terms = re.findall(r'\b[a-zA-Z]+\b', text.lower())

    for term in terms:

        if term not in inverted_index:
            inverted_index[term] = []

        # Avoid duplicate document IDs
        if doc_id not in inverted_index[term]:
            inverted_index[term].append(doc_id)


# ============================================================
# 2. B-TREE IMPLEMENTATION
# ============================================================

class BTreeNode:

    def __init__(self, leaf=False):
        self.leaf = leaf
        self.keys = []
        self.children = []


class BTree:

    def __init__(self, minimum_degree=2):
        self.t = minimum_degree
        self.root = BTreeNode(leaf=True)


    # --------------------------------------------------------
    # Search for a key
    # --------------------------------------------------------

    def search(self, key, node=None):

        if node is None:
            node = self.root

        i = 0

        while i < len(node.keys) and key > node.keys[i]:
            i += 1

        if i < len(node.keys) and key == node.keys[i]:
            return node

        if node.leaf:
            return None

        return self.search(key, node.children[i])


    # --------------------------------------------------------
    # Insert a new key
    # --------------------------------------------------------

    def insert(self, key):

        # Don't insert duplicates
        if self.search(key) is not None:
            return

        root = self.root

        # If root is full, split it
        if len(root.keys) == 2 * self.t - 1:

            new_root = BTreeNode(leaf=False)
            new_root.children.append(root)

            self.root = new_root

            self.split_child(new_root, 0)

            self.insert_non_full(new_root, key)

        else:
            self.insert_non_full(root, key)


    # --------------------------------------------------------
    # Split a full child
    # --------------------------------------------------------

    def split_child(self, parent, index):

        t = self.t

        full_child = parent.children[index]

        new_child = BTreeNode(leaf=full_child.leaf)

        # Middle key moves to parent
        middle_key = full_child.keys[t - 1]

        # Keys after middle go to new child
        new_child.keys = full_child.keys[t:]

        # Keys before middle stay in old child
        full_child.keys = full_child.keys[:t - 1]

        # If not leaf, split children too
        if not full_child.leaf:

            new_child.children = full_child.children[t:]

            full_child.children = full_child.children[:t]

        parent.children.insert(index + 1, new_child)

        parent.keys.insert(index, middle_key)


    # --------------------------------------------------------
    # Insert into a node that is not full
    # --------------------------------------------------------

    def insert_non_full(self, node, key):

        i = len(node.keys) - 1

        # If leaf, insert directly
        if node.leaf:

            node.keys.append(None)

            while i >= 0 and key < node.keys[i]:
                node.keys[i + 1] = node.keys[i]
                i -= 1

            node.keys[i + 1] = key

        else:

            # Find correct child
            while i >= 0 and key < node.keys[i]:
                i -= 1

            i += 1

            # If child is full, split it
            if len(node.children[i].keys) == 2 * self.t - 1:

                self.split_child(node, i)

                if key > node.keys[i]:
                    i += 1

            self.insert_non_full(node.children[i], key)


    # --------------------------------------------------------
    # In-order traversal
    # Returns all terms in sorted order
    # --------------------------------------------------------

    def inorder(self, node=None, result=None):

        if result is None:
            result = []

        if node is None:
            node = self.root

        if node.leaf:

            result.extend(node.keys)

        else:

            for i, key in enumerate(node.keys):

                self.inorder(node.children[i], result)

                result.append(key)

            self.inorder(node.children[-1], result)

        return result


# ============================================================
# 3. BUILD B-TREE TERM DICTIONARY
# ============================================================

btree = BTree()

for term in inverted_index:
    btree.insert(term)


# Get sorted dictionary from B-tree
term_dictionary = btree.inorder()


print("\n==============================")
print("TERM DICTIONARY")
print("==============================")

for term in term_dictionary:
    print(term)


# ============================================================
# 4. PREFIX SEARCH
#    Example: comp*
# ============================================================

def prefix_search(prefix):

    prefix = prefix.lower()

    # Find first possible position
    start = bisect_left(term_dictionary, prefix)

    matching_terms = []

    for i in range(start, len(term_dictionary)):

        term = term_dictionary[i]

        if term.startswith(prefix):
            matching_terms.append(term)

        else:
            # Since dictionary is sorted,
            # no later term can start with prefix
            break

    return matching_terms


# ============================================================
# 5. SUFFIX SEARCH
#    Example: *ing
# ============================================================

def suffix_search(suffix):

    suffix = suffix.lower()

    matching_terms = []

    for term in term_dictionary:

        if term.endswith(suffix):
            matching_terms.append(term)

    return matching_terms


# ============================================================
# 6. BUILD PERMUTERM INDEX
# ============================================================

permuterm_index = {}

for term in term_dictionary:

    # Add end-of-word symbol
    word = term + "$"

    # Generate every rotation
    for i in range(len(word)):

        rotation = word[i:] + word[:i]

        if rotation not in permuterm_index:
            permuterm_index[rotation] = []

        permuterm_index[rotation].append(term)


# ============================================================
# 7. PERMUTERM SEARCH
#    Example: comp*er
# ============================================================

def permuterm_search(query):

    query = query.lower()

    # Only one wildcard is supported
    if query.count("*") != 1:
        raise ValueError("Query must contain exactly one *")

    # Middle wildcard only
    if query.startswith("*") or query.endswith("*"):
        raise ValueError(
            "Permuterm search here is for a wildcard in the middle"
        )

    # Split query around *
    left, right = query.split("*")

    # Example:
    # comp*er
    #
    # left  = comp
    # right = er
    #
    # transformed = er$comp

    transformed = right + "$" + left

    matching_terms = set()

    # Search rotations
    for rotation, terms in permuterm_index.items():

        if rotation.startswith(transformed):

            matching_terms.update(terms)

    return transformed, sorted(matching_terms)


# ============================================================
# 8. GET DOCUMENT IDs FOR MATCHING TERMS
# ============================================================

def get_documents(matching_terms):

    result = set()

    for term in matching_terms:

        result.update(inverted_index[term])

    return sorted(result)


# ============================================================
# 9. TEST PREFIX QUERY
# ============================================================

print("\n==============================")
print("PREFIX SEARCH")
print("==============================")

query = "comp*"

prefix = query[:-1]

matching_terms = prefix_search(prefix)

print("Query:", query)
print("Matching terms:", matching_terms)
print("Document IDs:", get_documents(matching_terms))


# ============================================================
# 10. TEST SUFFIX QUERY
# ============================================================

print("\n==============================")
print("SUFFIX SEARCH")
print("==============================")

query = "*ing"

suffix = query[1:]

matching_terms = suffix_search(suffix)

print("Query:", query)
print("Matching terms:", matching_terms)
print("Document IDs:", get_documents(matching_terms))


# ============================================================
# 11. TEST MIDDLE WILDCARD
# ============================================================

print("\n==============================")
print("PERMUTERM SEARCH")
print("==============================")

query = "comp*er"

transformed, matching_terms = permuterm_search(query)

print("Query:", query)
print("Transformed query:", transformed)
print("Matching terms:", matching_terms)
print("Document IDs:", get_documents(matching_terms))























import re
from collections import defaultdict

documents = {
    1: "information retrieval systems process large collections of documents",
    2: "information processing techniques are used in computer systems",
    3: "machine learning improves information retrieval",
    4: "computer vision and machine learning are important research areas",
    5: "efficient retrieval systems support fast searching"
}

vocabulary = set()
term_docs = defaultdict(set)

for doc_id, text in documents.items():
    terms = re.findall(r'\b[a-z]+\b', text.lower())

    for term in terms:
        vocabulary.add(term)
        term_docs[term].add(doc_id)

vocabulary = sorted(vocabulary)


def generate_kgrams(term, k):
    term = "$" + term + "$"
    return {
        term[i:i + k]
        for i in range(len(term) - k + 1)
    }

index2 = defaultdict(set)
index3 = defaultdict(set)

for term in vocabulary:
    for gram in generate_kgrams(term, 2):
        index2[gram].add(term)

    for gram in generate_kgrams(term, 3):
        index3[gram].add(term)



def print_index(index, k):
    print(f"\n{'=' * 50}")
    print(f"{k}-GRAM INDEX")
    print('=' * 50)

    for gram in sorted(index):
        print(f"{gram}: {sorted(index[gram])}")


print_index(index2, 2)
print_index(index3, 3)


# Wildcard search using the K-gram index
def wildcard_search(query):
    query = query.lower()

    if query.count("*") != 1:
        print("Please enter a query containing one wildcard.")
        return []

    prefix, suffix = query.split("*")

    # Choose the appropriate index
    k = 3 if len(prefix) + len(suffix) >= 3 else 2
    index = index3 if k == 3 else index2

    # Generate grams from the fixed portions of the query.
    # Boundary markers are used only at the actual word boundaries.
    grams = set()

    if prefix:
        prefix_text = "$" + prefix

        for i in range(len(prefix_text) - k + 1):
            grams.add(prefix_text[i:i + k])

    if suffix:
        suffix_text = suffix + "$"

        for i in range(len(suffix_text) - k + 1):
            grams.add(suffix_text[i:i + k])

    # Retrieve candidates using the K-gram index
    if grams:
        candidate_sets = [index.get(g, set()) for g in grams]

        if any(not terms for terms in candidate_sets):
            candidates = set()
        else:
            candidates = set.intersection(
                *(set(terms) for terms in candidate_sets)
            )
    else:
        candidates = set(vocabulary)

    # Verify candidates against the complete wildcard pattern
    regex = "^" + re.escape(query).replace(r"\*", ".*") + "$"

    matches = [
        term for term in sorted(candidates)
        if re.fullmatch(regex, term)
    ]

    return matches


queries = [
    "comp*",
    "*ing",
    "infor*tion",
    "retr*al",
    "learn*"
]

print("\n\nWILDCARD SEARCH RESULTS")
print("=" * 50)

for query in queries:
    print("-"*10)
    print(f"\nQuery: {query}")

    matches = wildcard_search(query)

    if matches:
        for term in matches:
            print(f"Term: {term}")
            print(f"Document IDs: {sorted(term_docs[term])}\n")
    else:
        print("No matching terms found.")





import math
import re
from collections import Counter

documents = { 
    1: "information retrieval systems process large collections of documents", 
    2: "information processing techniques are used in computer systems", 
    3: "machine learning improves information retrieval", 
    4: "computer vision and machine learning are important research areas", 
    5: "efficient retrieval systems support fast searching" 
}
query = "information retrieval systems"

def preprocess(text):
    return re.findall(r'\b[a-z]+\b', text.lower())

doc_terms = { doc_id: preprocess(text) for doc_id, text in documents.items() }
N = len(documents)
df = Counter()
for terms in doc_terms.values():
    df.update(set(terms))

idf = { term: math.log10(N / count) for term, count in df.items() }

def tfidf(terms):
    counts = Counter(terms)
    return { term: counts[term] * idf[term] for term in counts }

doc_vectors = { doc_id: tfidf(terms) for doc_id, terms in doc_terms.items() }
query_vector = tfidf(preprocess(query))

all_terms = sorted(list(set(df.keys()) | set(preprocess(query))))

print("=== IDF TABLE ===")
print(f"{'Term':<15}{'IDF':<12}")
print("-" * 27)
for term in all_terms:
    print(f"{term:<15}{idf.get(term, 0):<12.4f}")

print("\n\n\n=== TF TABLE ===")
header_tf = f"{'Term':<15}" + "".join([f"D{d:<10}" for d in documents.keys()]) + f"{'Query':<10}"
print(header_tf)
print("-" * len(header_tf))
for term in all_terms:
    row = f"{term:<15}"
    for d in documents.keys():
        counts = Counter(doc_terms[d])
        row += f"{counts[term]:<11}"
    q_counts = Counter(preprocess(query))
    row += f"{q_counts[term]:<10}"
    print(row)

print("\n\n\n=== TF-IDF TABLE ===")
header_tfidf = f"{'Term':<15}" + "".join([f"D{d:<12}" for d in documents.keys()]) + f"{'Query':<12}"
print(header_tfidf)
print("-" * len(header_tfidf))
for term in all_terms:
    row = f"{term:<15}"
    for d in documents.keys():
        counts = Counter(doc_terms[d])
        val = counts[term] * idf.get(term, 0)
        row += f"{val:<12.4f}"
    q_counts = Counter(preprocess(query))
    q_val = q_counts[term] * idf.get(term, 0)
    row += f"{q_val:<12.4f}"
    print(row)

def cosine_similarity(v1, v2):
    dot_product = sum( value * v2.get(term, 0) for term, value in v1.items() )
    norm1 = math.sqrt(sum(value ** 2 for value in v1.values()))
    norm2 = math.sqrt(sum(value ** 2 for value in v2.values()))
    if norm1 == 0 or norm2 == 0:
        return 0
    return dot_product / (norm1 * norm2)

scores = []
for doc_id, vector in doc_vectors.items():
    score = cosine_similarity(query_vector, vector)
    scores.append((doc_id, score))
scores.sort(key=lambda x: (-x[1], x[0]))


print("\n\n\n=== Cosine Similarity Scores & Ranks ===")
print(f"\n{'Document ID':<15}{'Cosine Similarity':<22}{'Rank'}")
print("-" * 51)
for rank, (doc_id, score) in enumerate(scores, start=1):
    print(f"D{doc_id:<14}{score:<22.4f}{rank}")






import re

documents = {
    1: "information retrieval systems process large collections of documents",
    2: "information processing techniques are used in computer systems",
    3: "machine learning improves information retrieval",
    4: "computer vision and machine learning are important research areas",
    5: "efficient retrieval systems support fast searching"
}

query = "information retrieval"

def preprocess(text):
    return set(re.findall(r'\b[a-z]+\b', text.lower()))

query_terms = preprocess(query)
results = []

for doc_id, text in documents.items():
    doc_terms = preprocess(text)

    common_terms = query_terms & doc_terms
    union_terms = query_terms | doc_terms

    score = len(common_terms) / len(union_terms) if union_terms else 0

    results.append((
        doc_id,
        sorted(common_terms),
        score
    ))

results.sort(key=lambda x: (-x[2], x[0]))

print(f"{'Document ID':<15}{'Common Terms':<30}{'Jaccard Score':<18}{'Rank'}")

for rank, (doc_id, common, score) in enumerate(results, start=1):
    common_str = ", ".join(common) if common else "None"
    print(f"D{doc_id:<14}{common_str:<30}{score:<18.4f}{rank}")

































"""Information Retrieval Lab - Assignment 6
Text classification using Multinomial NB, Bernoulli NB, Rocchio and K-NN.

Install dependency:
    pip install numpy scikit-learn

Run:
    python IR_Lab_Assignment_6.py
"""

from collections import Counter
from math import log

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# ---------------------------------------------------------------------------
# Dataset from the assignment
# ---------------------------------------------------------------------------
train_documents = [
    "Chinese Beijing Chinese Shanghai trade",       # Document 1
    "Chinese Chinese Shanghai export factory",      # Document 2
    "Chinese Macao Beijing tariff",                 # Document 3
    "Shanghai Chinese market trade",                # Document 4
    "Beijing Chinese yuan export",                  # Document 5
    "Tokyo Japan Chinese trade export",             # Document 6
    "Tokyo Japan Osaka yen market",                 # Document 7
    "Japan Tokyo Chinese tariff",                   # Document 8
    "Delhi India trade market",                     # Document 9
    "Tokyo Osaka Japan yen export",                 # Document 10
]

# 'yes' = China, 'no' = not China
labels = np.array(["yes"] * 5 + ["no"] * 5)

test_document = "Chinese Chinese Chinese Chinese Tokyo Japan trade"  # Doc 11
classes = ["yes", "no"]

# Build the vocabulary using ONLY the training documents.
vocabulary = sorted(
    {word.lower() for document in train_documents for word in document.split()}
)
vocab_size = len(vocabulary)


def print_section(title):
    print("\n" + "=" * 78)
    print(title)
    print("=" * 78)


# ---------------------------------------------------------------------------
# Q1: Multinomial Naive Bayes with add-one (Laplace) smoothing
# ---------------------------------------------------------------------------

def multinomial_naive_bayes():
    print_section("Q1. MULTINOMIAL NAIVE BAYES")

    class_priors = {}
    conditional_probabilities = {}
    class_word_counts = {}
    class_total_words = {}

    for class_label in classes:
        class_documents = [
            document
            for document, label in zip(train_documents, labels)
            if label == class_label
        ]

        word_counts = Counter(
            word.lower()
            for document in class_documents
            for word in document.split()
        )

        total_words = sum(word_counts.values())
        class_word_counts[class_label] = word_counts
        class_total_words[class_label] = total_words
        class_priors[class_label] = len(class_documents) / len(train_documents)

        # Add-one smoothing: P(word | class) = (count(word, class) + 1)
        #                                      / (total_words_in_class + |V|)
        denominator = total_words + vocab_size
        conditional_probabilities[class_label] = {
            word: (word_counts[word] + 1) / denominator
            for word in vocabulary
        }

    print("\nClass prior probabilities:")
    for class_label in classes:
        print(f"P({class_label}) = {class_priors[class_label]:.4f}")

    print("\nConditional word probabilities P(word | class):")
    print(f"{'Word':<12}{'P(word|yes)':>16}{'P(word|no)':>16}")
    for word in vocabulary:
        p_yes = conditional_probabilities["yes"][word]
        p_no = conditional_probabilities["no"][word]
        print(f"{word:<12}{p_yes:>16.4f}{p_no:>16.4f}")

    # Work in log space to avoid numerical underflow.
    test_counts = Counter(word.lower() for word in test_document.split())
    log_scores = {}

    for class_label in classes:
        score = log(class_priors[class_label])
        for word, frequency in test_counts.items():
            score += frequency * log(conditional_probabilities[class_label][word])
        log_scores[class_label] = score

    prediction = max(log_scores, key=log_scores.get)
    print("\nTest document 11:", test_document)
    print("Log posterior scores (unnormalized):")
    for class_label in classes:
        print(f"  {class_label}: {log_scores[class_label]:.6f}")
    print(f"Predicted class: {prediction} ({'China' if prediction == 'yes' else 'Not China'})")
    return prediction


# ---------------------------------------------------------------------------
# Q2: Bernoulli Naive Bayes with add-one (Laplace) smoothing
# ---------------------------------------------------------------------------

def bernoulli_naive_bayes():
    print_section("Q2. BERNOULLI NAIVE BAYES")

    class_priors = {}
    present_probabilities = {}

    for class_label in classes:
        class_documents = [
            document
            for document, label in zip(train_documents, labels)
            if label == class_label
        ]
        document_sets = [
            set(word.lower() for word in document.split())
            for document in class_documents
        ]

        class_priors[class_label] = len(class_documents) / len(train_documents)

        # Add-one smoothing for a binary feature:
        # P(word present | class) = (documents containing word + 1)
        #                           / (number of class documents + 2)
        present_probabilities[class_label] = {
            word: (sum(word in doc_set for doc_set in document_sets) + 1)
            / (len(class_documents) + 2)
            for word in vocabulary
        }

    print("\nClass prior probabilities:")
    for class_label in classes:
        print(f"P({class_label}) = {class_priors[class_label]:.4f}")

    print("\nBernoulli conditional probabilities:")
    print("P(present | class) and P(absent | class) for every vocabulary word")
    print(
        f"{'Word':<12}{'Present yes':>13}{'Absent yes':>13}"
        f"{'Present no':>13}{'Absent no':>13}"
    )
    for word in vocabulary:
        p_yes = present_probabilities["yes"][word]
        p_no = present_probabilities["no"][word]
        print(
            f"{word:<12}{p_yes:>13.4f}{1 - p_yes:>13.4f}"
            f"{p_no:>13.4f}{1 - p_no:>13.4f}"
        )

    # Each vocabulary term is considered once: present OR absent.
    test_words = set(word.lower() for word in test_document.split())
    log_scores = {}

    for class_label in classes:
        score = log(class_priors[class_label])
        for word in vocabulary:
            p_present = present_probabilities[class_label][word]
            if word in test_words:
                score += log(p_present)
            else:
                score += log(1 - p_present)
        log_scores[class_label] = score

    prediction = max(log_scores, key=log_scores.get)
    print("\nTest document 11:", test_document)
    print("Log posterior scores (unnormalized):")
    for class_label in classes:
        print(f"  {class_label}: {log_scores[class_label]:.6f}")
    print(f"Predicted class: {prediction} ({'China' if prediction == 'yes' else 'Not China'})")
    return prediction


# ---------------------------------------------------------------------------
# Shared TF-IDF representation for Q3 and Q4
# ---------------------------------------------------------------------------

def build_tfidf_vectors():
    # Default TfidfVectorizer uses smoothed IDF and L2 normalization.
    vectorizer = TfidfVectorizer()
    training_matrix = vectorizer.fit_transform(train_documents)
    test_vector = vectorizer.transform([test_document])
    return vectorizer, training_matrix, test_vector


# ---------------------------------------------------------------------------
# Q3: Rocchio classifier using TF-IDF class centroids
# ---------------------------------------------------------------------------

def rocchio_classifier():
    print_section("Q3. ROCCHIO CLASSIFIER")

    vectorizer, training_matrix, test_vector = build_tfidf_vectors()
    class_centroids = {}
    centroid_matrix = []

    for class_label in classes:
        class_rows = training_matrix[labels == class_label]
        centroid = np.asarray(class_rows.mean(axis=0)).ravel()
        class_centroids[class_label] = centroid
        centroid_matrix.append(centroid)

    centroid_matrix = np.vstack(centroid_matrix)
    similarities = cosine_similarity(test_vector, centroid_matrix)[0]

    print("Cosine similarity between test document and class centroids:")
    for class_label, similarity in zip(classes, similarities):
        print(f"  {class_label}: {similarity:.6f}")

    prediction = classes[int(np.argmax(similarities))]
    print(f"Predicted class: {prediction} ({'China' if prediction == 'yes' else 'Not China'})")
    return prediction


# ---------------------------------------------------------------------------
# Q4: K-Nearest Neighbour using TF-IDF and cosine similarity
# ---------------------------------------------------------------------------

def knn_classifier(k=3):
    print_section(f"Q4. K-NEAREST NEIGHBOUR (K = {k})")

    _, training_matrix, test_vector = build_tfidf_vectors()
    similarities = cosine_similarity(test_vector, training_matrix)[0]

    # Sort in descending order of cosine similarity.
    nearest_indices = np.argsort(similarities)[::-1][:k]

    print(f"The {k} nearest training documents:")
    neighbor_labels = []
    for rank, index in enumerate(nearest_indices, start=1):
        neighbor_label = labels[index]
        neighbor_labels.append(neighbor_label)
        print(
            f"  Rank {rank}: Document {index + 1}, "
            f"class = {neighbor_label}, cosine similarity = {similarities[index]:.6f}"
        )

    votes = Counter(neighbor_labels)
    # In a vote tie, choose the class whose neighbour is closest.
    first_rank = {}
    for rank, index in enumerate(nearest_indices):
        first_rank.setdefault(labels[index], rank)
    prediction = max(votes, key=lambda label: (votes[label], -first_rank[label]))

    print(f"Votes: yes = {votes['yes']}, no = {votes['no']}")
    print(f"Predicted class: {prediction} ({'China' if prediction == 'yes' else 'Not China'})")
    return prediction


# ---------------------------------------------------------------------------
# Q5: Compare the four classifiers
# ---------------------------------------------------------------------------

def main():
    print("INFORMATION RETRIEVAL LAB - ASSIGNMENT 6")
    print("Test document 11:", test_document)
    print("Training documents:", len(train_documents))
    print("Vocabulary size:", vocab_size)

    results = {
        "Multinomial Naive Bayes": multinomial_naive_bayes(),
        "Bernoulli Naive Bayes": bernoulli_naive_bayes(),
        "Rocchio": rocchio_classifier(),
        "K-NN (K=3)": knn_classifier(k=3),
    }

    print_section("Q5. CLASSIFICATION COMPARISON")
    for classifier, prediction in results.items():
        meaning = "China" if prediction == "yes" else "Not China"
        print(f"{classifier:<26}: {prediction} ({meaning})")

    unique_predictions = set(results.values())
    if len(unique_predictions) == 1:
        print("All four classifiers assign the same class.")
    else:
        print("The classifiers do not all assign the same class.")


if __name__ == "__main__":
    main()



































"""Information Retrieval Lab - Assignment 7

Clustering and clustering evaluation:
Q1: K-Means with three different initial seed selections
Q2: Purity
Q3: Rand Index
Q4: Single-link and complete-link HAC from a similarity matrix
Q5: Cross-cluster-average (centroid-style) and pooled group-average HAC

Dependencies:
    pip install numpy matplotlib scikit-learn scipy
"""

from itertools import combinations

import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
from sklearn.cluster import KMeans
from sklearn.metrics import rand_score
from scipy.cluster.hierarchy import dendrogram

OUTPUT_DIR = Path(__file__).resolve().parent


# ---------------------------------------------------------------------------
# Q1. K-Means with K = 3
# ---------------------------------------------------------------------------

X = np.array([
    (1, 1), (1, 2), (2, 1), (2, 2),
    (8, 8), (8, 9), (9, 8), (9, 9),
    (4, 7), (5, 7), (4, 8), (5, 8)
], dtype=float)


def run_kmeans_experiments():
    print("=" * 78)
    print("Q1. K-MEANS CLUSTERING (K = 3)")
    print("=" * 78)

    runs = []
    random_states = [0, 1, 2]

    for run_number, random_state in enumerate(random_states, start=1):
        # Pick and display three distinct initial data points reproducibly.
        rng = np.random.default_rng(random_state)
        seed_indices = rng.choice(len(X), size=3, replace=False)
        initial_centers = X[seed_indices].copy()

        model = KMeans(
            n_clusters=3,
            init=initial_centers,
            n_init=1,
            random_state=random_state,
            max_iter=300,
            tol=1e-6
        )
        labels = model.fit_predict(X)

        runs.append({
            "run": run_number,
            "random_state": random_state,
            "seed_indices": seed_indices,
            "initial_centers": initial_centers,
            "model": model,
            "labels": labels,
            "centroids": model.cluster_centers_,
            "inertia": float(model.inertia_),
        })

        print(f"\nRun {run_number} (random_state = {random_state})")
        print("Initial seed points:")
        for idx, point in zip(seed_indices, initial_centers):
            print(f"  X{idx + 1} = ({point[0]:.0f}, {point[1]:.0f})")

        print("Final centroids:")
        for cluster_id, centroid in enumerate(model.cluster_centers_, start=1):
            print(f"  Cluster {cluster_id}: ({centroid[0]:.4f}, {centroid[1]:.4f})")

        print("Cluster assignments:")
        for point_id, (point, label) in enumerate(zip(X, labels), start=1):
            print(f"  X{point_id} {tuple(int(value) for value in point)} -> Cluster {label + 1}")
        print(f"RSS / inertia = {model.inertia_:.4f}")

    best_run = min(runs, key=lambda run: run["inertia"])
    print("\nBest run (lowest RSS): Run", best_run["run"])
    print(f"Lowest RSS = {best_run['inertia']:.4f}")

    # Plot the best run. Cluster IDs are the labels returned by KMeans.
    plt.figure(figsize=(8, 6))
    for cluster_id in range(3):
        members = X[best_run["labels"] == cluster_id]
        plt.scatter(members[:, 0], members[:, 1], s=65,
                    label=f"Cluster {cluster_id + 1}")
    centroids = best_run["centroids"]
    plt.scatter(centroids[:, 0], centroids[:, 1], marker="X", s=220,
                edgecolors="black", linewidths=1.2, label="Centroids")
    for i, point in enumerate(X, start=1):
        plt.annotate(f"X{i}", (point[0], point[1]), xytext=(5, 5),
                     textcoords="offset points", fontsize=8)
    plt.title(f"K-Means (best run: {best_run['run']}, RSS={best_run['inertia']:.2f})")
    plt.xlabel("x1")
    plt.ylabel("x2")
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "Q1_KMeans_Best_Run.png", dpi=160)
    plt.close()
    print("Scatter plot saved as Q1_KMeans_Best_Run.png")

    return runs, best_run


# ---------------------------------------------------------------------------
# Q2. Purity
# ---------------------------------------------------------------------------

TRUE_CLASSES = ["A", "A", "A", "B", "B", "B", "C", "C"]
CLUSTERS = [1, 1, 2, 2, 2, 3, 3, 3]


def make_contingency_table(true_classes, cluster_labels):
    classes = sorted(set(true_classes))
    cluster_ids = sorted(set(cluster_labels))
    table = {
        cluster_id: {
            class_name: sum(
                1 for true_class, assigned_cluster
                in zip(true_classes, cluster_labels)
                if assigned_cluster == cluster_id and true_class == class_name
            )
            for class_name in classes
        }
        for cluster_id in cluster_ids
    }
    return classes, cluster_ids, table


def purity_from_table(table):
    total_documents = sum(sum(class_counts.values()) for class_counts in table.values())
    if total_documents == 0:
        return 0.0
    correct = sum(max(class_counts.values()) for class_counts in table.values())
    return correct / total_documents


def run_purity():
    print("\n" + "=" * 78)
    print("Q2. CLUSTERING EVALUATION USING PURITY")
    print("=" * 78)

    classes, cluster_ids, table = make_contingency_table(TRUE_CLASSES, CLUSTERS)
    print("\nContingency table (rows = clusters, columns = true classes):")
    print("Cluster  " + "  ".join(f"{c:>5}" for c in classes) + "  Total")
    for cluster_id in cluster_ids:
        values = [table[cluster_id][c] for c in classes]
        print(f"{cluster_id:>7}  " + "  ".join(f"{v:>5}" for v in values)
              + f"  {sum(values):>5}")

    row_maxima = [max(table[c].values()) for c in cluster_ids]
    total = len(TRUE_CLASSES)
    print("\nManual calculation:")
    print(f"Purity = ({' + '.join(map(str, row_maxima))}) / {total}")
    manual_purity = sum(row_maxima) / total
    function_purity = purity_from_table(table)
    print(f"Manual Purity   = {manual_purity:.4f}")
    print(f"Function Purity = {function_purity:.4f}")

    # Every document is put in its own cluster.
    singleton_clusters = list(range(1, len(TRUE_CLASSES) + 1))
    _, singleton_ids, singleton_table = make_contingency_table(
        TRUE_CLASSES, singleton_clusters
    )
    singleton_purity = purity_from_table(singleton_table)
    print("\nEvery document in its own cluster:")
    print(f"Number of clusters = {len(singleton_ids)}")
    print(f"Purity = {singleton_purity:.4f}")
    print("Explanation: with one document per cluster, every cluster is pure by "
          "construction. Purity becomes 1 even though the clustering provides "
          "no useful grouping, so it can be overly optimistic when there are "
          "many clusters.")

    return function_purity, singleton_purity


# ---------------------------------------------------------------------------
# Q3. Rand Index
# ---------------------------------------------------------------------------


def calculate_rand_index(true_classes, cluster_labels):
    ss = dd = sd = ds = 0
    # ss: same cluster, same class
    # dd: different cluster, different class
    # sd: same cluster, different class
    # ds: different cluster, same class
    for i, j in combinations(range(len(true_classes)), 2):
        same_class = true_classes[i] == true_classes[j]
        same_cluster = cluster_labels[i] == cluster_labels[j]

        if same_cluster and same_class:
            ss += 1
        elif not same_cluster and not same_class:
            dd += 1
        elif same_cluster and not same_class:
            sd += 1
        else:
            ds += 1

    total_pairs = len(true_classes) * (len(true_classes) - 1) // 2
    rand_index = (ss + dd) / total_pairs if total_pairs else 0.0
    return {
        "same_same": ss,
        "different_different": dd,
        "same_different": sd,
        "different_same": ds,
        "total_pairs": total_pairs,
        "rand_index": rand_index,
    }


def run_rand_index():
    print("\n" + "=" * 78)
    print("Q3. CLUSTERING EVALUATION USING RAND INDEX")
    print("=" * 78)

    result = calculate_rand_index(TRUE_CLASSES, CLUSTERS)
    print("\nPair counts:")
    print("  Same cluster and same class (SS):       ", result["same_same"])
    print("  Different cluster and different class (DD):", result["different_different"])
    print("  Same cluster but different classes (SD): ", result["same_different"])
    print("  Different clusters but same class (DS): ", result["different_same"])
    print("  Total unordered pairs:                   ", result["total_pairs"])
    print(f"\nRand Index = (SS + DD) / Total pairs = "
          f"({result['same_same']} + {result['different_different']}) / "
          f"{result['total_pairs']} = {result['rand_index']:.4f}")

    try:
        sklearn_result = rand_score(TRUE_CLASSES, CLUSTERS)
        print(f"sklearn.metrics.rand_score = {sklearn_result:.4f}")
    except Exception as exc:
        print("Could not calculate sklearn rand_score:", exc)

    print("\nComparison:")
    print("  Purity measures the fraction of documents that belong to the "
          "majority true class in their assigned cluster. It focuses on "
          "cluster composition and can increase when clusters are split.")
    print("  Rand Index considers every document pair. It rewards both pairs "
          "put together when they share a class and pairs separated when "
          "their classes differ, while also accounting for the two types "
          "of disagreement.")
    return result


# ---------------------------------------------------------------------------
# Q4 and Q5. Hierarchical Agglomerative Clustering from similarities
# ---------------------------------------------------------------------------

DOCS = ["D1", "D2", "D3", "D4", "D5"]
SIMILARITY = np.array([
    [1.00, 0.10, 0.41, 0.52, 0.35],
    [0.10, 1.00, 0.64, 0.47, 0.86],
    [0.41, 0.64, 1.00, 0.44, 0.80],
    [0.52, 0.47, 0.44, 1.00, 0.76],
    [0.35, 0.86, 0.80, 0.76, 1.00]
], dtype=float)


def cluster_similarity(cluster_a, cluster_b, method, similarity_matrix):
    cross_values = [similarity_matrix[i, j]
                    for i in cluster_a for j in cluster_b]

    if method == "single":
        return float(max(cross_values))
    if method == "complete":
        return float(min(cross_values))
    if method == "centroid_cross_average":
        # Mean similarity over all pairs with one document in each cluster.
        return float(np.mean(cross_values))
    if method == "group_average_pooled":
        # Assignment's group-average definition: mean over every distinct
        # document pair in the union, including pairs internal to either
        # original cluster, but excluding self-similarity terms.
        union = sorted(set(cluster_a) | set(cluster_b))
        within_values = [similarity_matrix[i, j]
                         for i, j in combinations(union, 2)]
        return float(np.mean(within_values))
    raise ValueError(f"Unknown HAC method: {method}")


def hac(similarity_matrix, method):
    n = similarity_matrix.shape[0]
    active = {i: (i,) for i in range(n)}
    next_cluster_id = n
    merges = []
    linkage_rows = []

    while len(active) > 1:
        cluster_ids = sorted(active)
        best_pair = None
        best_score = -float("inf")

        for id_a, id_b in combinations(cluster_ids, 2):
            score = cluster_similarity(
                active[id_a], active[id_b], method, similarity_matrix
            )
            # Stable tie-breaking: first pair in sorted cluster-ID order.
            if score > best_score + 1e-12:
                best_score = score
                best_pair = (id_a, id_b)

        id_a, id_b = best_pair
        members_a = active.pop(id_a)
        members_b = active.pop(id_b)
        merged_members = tuple(sorted(members_a + members_b))
        new_id = next_cluster_id
        next_cluster_id += 1

        merges.append({
            "left_id": id_a,
            "right_id": id_b,
            "left_members": members_a,
            "right_members": members_b,
            "merged_members": merged_members,
            "similarity": best_score,
        })

        # A dendrogram uses distances. For Q4 single/complete similarity,
        # distance = 1 - similarity produces corresponding linkage heights.
        if method in ("single", "complete"):
            linkage_rows.append([
                id_a, id_b, 1.0 - best_score,
                len(merged_members)
            ])

        active[new_id] = merged_members

    return merges, active, np.array(linkage_rows, dtype=float)


def format_members(members):
    return "{" + ", ".join(DOCS[i] for i in members) + "}"


def print_merge_sequence(title, merges):
    print(f"\n{title}")
    for step, merge in enumerate(merges, start=1):
        left = format_members(merge["left_members"])
        right = format_members(merge["right_members"])
        merged = format_members(merge["merged_members"])
        print(f"  Merge {step}: {left} + {right} -> {merged}; "
              f"similarity = {merge['similarity']:.4f}")


def clusters_after_two_groups(merges, n_documents):
    active = {i: (i,) for i in range(n_documents)}
    next_id = n_documents
    for merge in merges[:-1]:
        # The recorded left/right IDs refer to the active cluster IDs at step.
        left_id = merge["left_id"]
        right_id = merge["right_id"]
        members = tuple(sorted(active.pop(left_id) + active.pop(right_id)))
        active[next_id] = members
        next_id += 1
    return sorted(active.values(), key=lambda group: min(group))


def plot_dendrogram(linkage_matrix, method_name, filename):
    plt.figure(figsize=(8, 5))
    dendrogram(linkage_matrix, labels=DOCS)
    plt.title(f"{method_name} Hierarchical Clustering Dendrogram")
    plt.xlabel("Documents")
    plt.ylabel("Distance (1 - similarity)")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / filename, dpi=160)
    plt.close()


def run_hierarchical_clustering():
    print("\n" + "=" * 78)
    print("Q4. HIERARCHICAL CLUSTERING: SINGLE-LINK AND COMPLETE-LINK")
    print("=" * 78)

    single_merges, _, single_linkage = hac(SIMILARITY, "single")
    complete_merges, _, complete_linkage = hac(SIMILARITY, "complete")

    print_merge_sequence("Single-link (maximum pairwise similarity):", single_merges)
    single_cut = clusters_after_two_groups(single_merges, len(DOCS))
    print("Clusters after cutting to 2 clusters:",
          [format_members(group) for group in single_cut])
    plot_dendrogram(single_linkage, "Single-link", "Q4_Single_Link_Dendrogram.png")
    print("Dendrogram saved as Q4_Single_Link_Dendrogram.png")

    print_merge_sequence("Complete-link (minimum pairwise similarity):", complete_merges)
    complete_cut = clusters_after_two_groups(complete_merges, len(DOCS))
    print("Clusters after cutting to 2 clusters:",
          [format_members(group) for group in complete_cut])
    plot_dendrogram(complete_linkage, "Complete-link", "Q4_Complete_Link_Dendrogram.png")
    print("Dendrogram saved as Q4_Complete_Link_Dendrogram.png")

    print("\n" + "=" * 78)
    print("Q5. CENTROID-STYLE AND GROUP-AVERAGE HAC")
    print("=" * 78)

    centroid_merges, _, _ = hac(SIMILARITY, "centroid_cross_average")
    group_merges, _, _ = hac(SIMILARITY, "group_average_pooled")

    print_merge_sequence(
        "Centroid-style similarity (average of all cross-cluster pairs):",
        centroid_merges
    )
    print_merge_sequence(
        "Group-average (average of all distinct pairs within the merged group):",
        group_merges
    )

    print("\nDefinition note:")
    print("  The centroid-style rule averages only cross-cluster similarities "
          "when comparing two candidate clusters.")
    print("  The assignment's group-average rule averages all distinct pairs "
          "inside the proposed merged group, including pairs that were "
          "already within either cluster. Self-similarities are excluded.")

    return single_merges, complete_merges, centroid_merges, group_merges


def main():
    run_kmeans_experiments()
    run_purity()
    run_rand_index()
    run_hierarchical_clustering()
    print("\nAll questions completed.")


if __name__ == "__main__":
    main()





























import numpy as np
import matplotlib.pyplot as plt

# 1. Represent the directed graph using an adjacency list
graph = {
    'A': ['B', 'C', 'D'],
    'B': ['C', 'E'],
    'C': ['A', 'D', 'F'],
    'D': ['C', 'E', 'G'],
    'E': ['F', 'H'],
    'F': ['B', 'G'],
    'G': ['A', 'H'],
    'H': ['D', 'E']
}

# 2. Initialize parameters
pages = list(graph.keys())
N = len(pages)
d = 0.85
max_iterations = 20
tolerance = 1e-8

# Initialize PageRank equally
pagerank = {page: 1 / N for page in pages}

# Store iteration history
history = []

print("Initial PageRank:")
print(pagerank)

# 3. Implement PageRank algorithm
for iteration in range(1, max_iterations + 1):

    new_rank = {}

    for page in pages:
        rank_sum = 0

        # Find all pages linking to the current page
        for other_page in pages:
            if page in graph[other_page]:
                rank_sum += pagerank[other_page] / len(graph[other_page])

        # PageRank formula
        new_rank[page] = (1 - d) / N + d * rank_sum

    # Check convergence
    difference = sum(
        abs(new_rank[p] - pagerank[p]) for p in pages
    )

    pagerank = new_rank.copy()
    history.append(pagerank.copy())

    # 4. Display scores after each iteration
    print(f"\nIteration {iteration}:")
    for page in pages:
        print(f"Page {page}: {pagerank[page]:.8f}")

    if difference < tolerance:
        print("\nConvergence reached.")
        break

# 5. Rank pages in descending order
ranking = sorted(
    pagerank.items(),
    key=lambda x: x[1],
    reverse=True
)

print("\nFinal PageRank Ranking:")
for rank, (page, score) in enumerate(ranking, 1):
    print(f"{rank}. Page {page}: {score:.8f}")

print("\nHighest PageRank:", ranking[0][0])

# 6. Plot convergence trend
for page in pages:
    scores = [iteration[page] for iteration in history]
    plt.plot(range(1, len(scores) + 1), scores, marker='o', label=page)

plt.xlabel("Iteration")
plt.ylabel("PageRank Score")
plt.title("PageRank Convergence")
plt.legend()
plt.grid(True)
plt.show()




import numpy as np

# 1. Define the directed graph
graph = {
    'A': ['B', 'C', 'D'],
    'B': ['C', 'E'],
    'C': ['A', 'D', 'F'],
    'D': ['C', 'E', 'G'],
    'E': ['F', 'H'],
    'F': ['B', 'G'],
    'G': ['A', 'H'],
    'H': ['D', 'E']
}

pages = list(graph.keys())
N = len(pages)

# 2. Construct adjacency matrix
# A[i][j] = 1 means page i links to page j
A = np.zeros((N, N))

for i, page in enumerate(pages):
    for linked_page in graph[page]:
        j = pages.index(linked_page)
        A[i][j] = 1

print("Adjacency Matrix:")
print(A)

# 3. Initialize hub and authority scores
hub = np.ones(N)
authority = np.ones(N)

max_iterations = 20
tolerance = 1e-8

# 4. Iteratively update scores
for iteration in range(1, max_iterations + 1):

    old_hub = hub.copy()
    old_authority = authority.copy()

    # Authority = transpose of adjacency matrix * hub
    authority = A.T @ hub

    # Normalize authority scores
    authority = authority / np.linalg.norm(authority)

    # Hub = adjacency matrix * authority
    hub = A @ authority

    # Normalize hub scores
    hub = hub / np.linalg.norm(hub)

    # Display scores
    print(f"\nIteration {iteration}:")

    for i, page in enumerate(pages):
        print(
            f"Page {page}: "
            f"Hub = {hub[i]:.8f}, "
            f"Authority = {authority[i]:.8f}"
        )

    # Check convergence
    difference = (
        np.linalg.norm(hub - old_hub) +
        np.linalg.norm(authority - old_authority)
    )

    if difference < tolerance:
        print("\nConvergence reached.")
        break

# 5. Rank pages by hub score
hub_ranking = sorted(
    zip(pages, hub),
    key=lambda x: x[1],
    reverse=True
)

# Rank pages by authority score
authority_ranking = sorted(
    zip(pages, authority),
    key=lambda x: x[1],
    reverse=True
)

print("\nHub Ranking:")
for rank, (page, score) in enumerate(hub_ranking, 1):
    print(f"{rank}. Page {page}: {score:.8f}")

print("\nAuthority Ranking:")
for rank, (page, score) in enumerate(authority_ranking, 1):
    print(f"{rank}. Page {page}: {score:.8f}")

print("\nHighest Hub:", hub_ranking[0][0])
print("Highest Authority:", authority_ranking[0][0])






import numpy as np

# 1. User-item rating matrix
# 0 represents an unrated item

R = np.array([
    [5, 4, 0, 1, 0, 3, 0, 0],
    [4, 0, 0, 2, 1, 0, 0, 3],
    [0, 5, 4, 0, 0, 2, 1, 0],
    [1, 0, 5, 4, 0, 0, 2, 0],
    [0, 1, 4, 5, 3, 0, 0, 2],
    [3, 0, 2, 0, 5, 4, 0, 1],
    [0, 3, 0, 2, 4, 0, 5, 0],
    [2, 0, 1, 0, 3, 5, 4, 0]
], dtype=float)

num_users, num_items = R.shape

print("User-Item Rating Matrix:")
print(R)

# 2. Calculate User-User Cosine Similarity
user_similarity = np.zeros((num_users, num_users))

for u in range(num_users):
    for v in range(num_users):

        # Find commonly rated items
        common = (R[u] > 0) & (R[v] > 0)

        if np.any(common):
            r1 = R[u, common]
            r2 = R[v, common]

            denominator = np.linalg.norm(r1) * np.linalg.norm(r2)

            if denominator != 0:
                user_similarity[u, v] = np.dot(r1, r2) / denominator

print("\nUser-User Similarity Matrix:")
print(np.round(user_similarity, 3))

# 3. Calculate Item-Item Cosine Similarity
item_similarity = np.zeros((num_items, num_items))

for i in range(num_items):
    for j in range(num_items):

        # Find users who rated both items
        common = (R[:, i] > 0) & (R[:, j] > 0)

        if np.any(common):
            r1 = R[common, i]
            r2 = R[common, j]

            denominator = np.linalg.norm(r1) * np.linalg.norm(r2)

            if denominator != 0:
                item_similarity[i, j] = np.dot(r1, r2) / denominator

print("\nItem-Item Similarity Matrix:")
print(np.round(item_similarity, 3))


# 4. User-Based Collaborative Filtering
def user_based_predict(user, item):

    numerator = 0
    denominator = 0

    for other_user in range(num_users):

        if other_user == user:
            continue

        # Use only users who rated this item
        if R[other_user, item] > 0:

            similarity = user_similarity[user, other_user]

            numerator += similarity * R[other_user, item]
            denominator += abs(similarity)

    if denominator == 0:
        return 0

    return numerator / denominator


# 5. Item-Based Collaborative Filtering
def item_based_predict(user, item):

    numerator = 0
    denominator = 0

    for other_item in range(num_items):

        if other_item == item:
            continue

        # Use only items rated by this user
        if R[user, other_item] > 0:

            similarity = item_similarity[item, other_item]

            numerator += similarity * R[user, other_item]
            denominator += abs(similarity)

    if denominator == 0:
        return 0

    return numerator / denominator


# 6. Select users for recommendation
selected_users = [0, 1]

for user in selected_users:

    print(f"\n{'='*50}")
    print(f"Recommendations for User U{user + 1}")
    print(f"{'='*50}")

    user_predictions = {}
    item_predictions = {}

    # Predict all missing ratings
    for item in range(num_items):

        if R[user, item] == 0:

            user_predictions[item] = user_based_predict(user, item)
            item_predictions[item] = item_based_predict(user, item)

    print("\nPredicted Ratings:")
    print("Item\tUser-Based\tItem-Based")

    for item in user_predictions:
        print(
            f"Item {item + 1}\t"
            f"{user_predictions[item]:.3f}\t\t"
            f"{item_predictions[item]:.3f}"
        )

    # 7. Generate Top-3 recommendations
    user_top3 = sorted(
        user_predictions.items(),
        key=lambda x: x[1],
        reverse=True
    )[:3]

    item_top3 = sorted(
        item_predictions.items(),
        key=lambda x: x[1],
        reverse=True
    )[:3]

    print("\nTop 3 User-Based Recommendations:")
    for item, score in user_top3:
        print(f"Item {item + 1}: {score:.3f}")

    print("\nTop 3 Item-Based Recommendations:")
    for item, score in item_top3:
        print(f"Item {item + 1}: {score:.3f}")


# 8. Compare both methods
print("\nComparison:")
print("User-based filtering uses similarities between users.")
print("Item-based filtering uses similarities between items.")
print("Both methods use only commonly rated items/users.")
print("Sparse data can reduce the reliability of similarity scores.")






import numpy as np
from collections import defaultdict

# 1. English-Foreign parallel corpus
corpus = [
    ("the house is small", "la maison est petite"),
    ("the book is interesting", "le livre est interessant"),
    ("a small house", "une petite maison"),
    ("a new book", "un nouveau livre"),
    ("the child reads a book", "l enfant lit un livre"),
    ("the woman reads the book", "la femme lit le livre"),
    ("a child likes the house", "un enfant aime la maison"),
    ("the man likes a new book", "l homme aime un nouveau livre"),
    ("the house is beautiful", "la maison est belle"),
    ("the woman likes the small house", "la femme aime la petite maison"),
    ("a man reads an interesting book", "un homme lit un livre interessant"),
    ("the child likes a beautiful book", "l enfant aime un beau livre")
]

# 2. Preprocessing and tokenization
sentence_pairs = []

english_vocab = set()
foreign_vocab = set()

for english, foreign in corpus:

    e_words = english.lower().split()
    f_words = foreign.lower().split()

    # Add NULL token to English sentence
    e_words = ["NULL"] + e_words

    sentence_pairs.append((e_words, f_words))

    english_vocab.update(e_words)
    foreign_vocab.update(f_words)

print("English Vocabulary:", sorted(english_vocab))
print("\nForeign Vocabulary:", sorted(foreign_vocab))

# 3. Initialize translation probabilities uniformly
# t(f|e) = probability of foreign word f given English word e

translation_prob = {}

for e in english_vocab:
    for f in foreign_vocab:
        translation_prob[(f, e)] = 1 / len(foreign_vocab)

# 4. EM Algorithm
max_iterations = 10

for iteration in range(1, max_iterations + 1):

    # Expected counts
    count_fe = defaultdict(float)
    count_e = defaultdict(float)

    # E-step
    for e_words, f_words in sentence_pairs:

        for f in f_words:

            # Calculate normalization denominator
            denominator = sum(
                translation_prob[(f, e)]
                for e in e_words
            )

            # Calculate expected alignment probabilities
            for e in e_words:

                delta = translation_prob[(f, e)] / denominator

                count_fe[(f, e)] += delta
                count_e[e] += delta

    # M-step
    for e in english_vocab:
        for f in foreign_vocab:

            if count_e[e] > 0:
                translation_prob[(f, e)] = (
                    count_fe[(f, e)] / count_e[e]
                )

    # 5. Calculate corpus log-likelihood
    log_likelihood = 0

    for e_words, f_words in sentence_pairs:

        for f in f_words:

            probability = sum(
                translation_prob[(f, e)]
                for e in e_words
            )

            log_likelihood += np.log(probability)

    print(
        f"Iteration {iteration}: "
        f"Log-Likelihood = {log_likelihood:.6f}"
    )

    # 6. Display relevant translation probabilities
    if iteration in [1, 5, 10]:

        print(f"\nTranslation Probabilities after Iteration {iteration}:")

        for f in sorted(foreign_vocab):

            translations = []

            for e in english_vocab:
                translations.append(
                    (e, translation_prob[(f, e)])
                )

            translations.sort(
                key=lambda x: x[1],
                reverse=True
            )

            print(f"\nForeign Word: {f}")

            for e, probability in translations[:3]:
                print(f"  {e}: {probability:.6f}")


# 7. Final most probable English translation for each foreign word
print("\nFinal Most Probable Translations:")

for f in sorted(foreign_vocab):

    best_english = max(
        english_vocab,
        key=lambda e: translation_prob[(f, e)]
    )

    probability = translation_prob[(f, best_english)]

    print(
        f"{f} -> {best_english} "
        f"(Probability: {probability:.6f})"
    )

# 8. Save complete translation probability table to CSV
import pandas as pd

probability_table = pd.DataFrame(
    index=sorted(foreign_vocab),
    columns=sorted(english_vocab)
)

for f in foreign_vocab:
    for e in english_vocab:
        probability_table.loc[f, e] = translation_prob[(f, e)]

probability_table = probability_table.astype(float)

probability_table.to_csv("translation_probabilities.csv")

print("\nComplete probability table saved to translation_probabilities.csv")







import numpy as np

# 1. Define parallel corpus and word alignments
# Alignment positions are 1-based: (English position, Foreign position)

sentence_pairs = [
    {
        "english": "the small child reads a book",
        "foreign": "l enfant petit lit un livre",
        "alignments": [(1,1), (2,3), (3,2), (4,4), (5,5), (6,6)]
    },
    {
        "english": "the woman likes the beautiful house",
        "foreign": "la femme aime la belle maison",
        "alignments": [(1,1), (2,2), (3,3), (4,4), (5,5), (6,6)]
    },
    {
        "english": "a young man reads an interesting book",
        "foreign": "un jeune homme lit un livre interessant",
        "alignments": [(1,1), (2,2), (3,3), (4,4), (5,5), (6,7), (7,6)]
    },
    {
        "english": "the child plays in the garden",
        "foreign": "l enfant joue dans le jardin",
        "alignments": [(1,1), (1,2), (2,2), (3,3), (4,4), (5,5), (6,6)]
    },
    {
        "english": "the old house has a large garden",
        "foreign": "la vieille maison a un grand jardin",
        "alignments": [(1,1), (2,2), (3,3), (4,4), (5,5), (6,6), (7,7)]
    }
]


# 2. Construct and display alignment matrices
def display_alignment(english, foreign, alignments):

    e_words = english.split()
    f_words = foreign.split()

    matrix = np.zeros((len(e_words), len(f_words)), dtype=int)

    for e, f in alignments:
        matrix[e - 1][f - 1] = 1

    print("\nEnglish Words:", e_words)
    print("Foreign Words:", f_words)

    print("\nEnglish-to-Foreign Alignment Matrix:")
    print(matrix)

    print("\nForeign-to-English Alignment Matrix:")
    print(matrix.T)

    return matrix


# 3. Phrase extraction algorithm
def extract_phrases(english, foreign, alignments):

    e_words = english.split()
    f_words = foreign.split()

    e_len = len(e_words)
    f_len = len(f_words)

    # Convert alignment links to zero-based indexing
    links = [(e - 1, f - 1) for e, f in alignments]

    # Store extracted phrase pairs without duplicates
    phrase_pairs = set()

    # 4. Generate all possible contiguous English spans
    for e_start in range(e_len):

        for e_end in range(e_start, e_len):

            # Find all foreign positions aligned to this English span
            aligned_foreign = [
                f for e, f in links
                if e_start <= e <= e_end
            ]

            # Skip spans having no alignment links
            if not aligned_foreign:
                continue

            f_start = min(aligned_foreign)
            f_end = max(aligned_foreign)

            # 5. Check phrase alignment consistency
            consistent = True

            for e, f in links:

                # English word inside phrase aligned outside foreign phrase
                if e_start <= e <= e_end:
                    if not (f_start <= f <= f_end):
                        consistent = False
                        break

                # Foreign word inside phrase aligned outside English phrase
                if f_start <= f <= f_end:
                    if not (e_start <= e <= e_end):
                        consistent = False
                        break

            if not consistent:
                continue

            # 6. Find unaligned foreign words
            aligned_positions = {f for e, f in links}

            # Expand foreign phrase boundaries using unaligned words
            left_extensions = [f_start]
            pos = f_start - 1

            while pos >= 0 and pos not in aligned_positions:
                left_extensions.append(pos)
                pos -= 1

            right_extensions = [f_end]
            pos = f_end + 1

            while pos < f_len and pos not in aligned_positions:
                right_extensions.append(pos)
                pos += 1

            # Generate all permitted boundary expansions
            for new_start in left_extensions:
                for new_end in right_extensions:

                    english_phrase = " ".join(
                        e_words[e_start:e_end + 1]
                    )

                    foreign_phrase = " ".join(
                        f_words[new_start:new_end + 1]
                    )

                    phrase_pairs.add(
                        (english_phrase, foreign_phrase)
                    )

    return sorted(phrase_pairs)


# 7. Test on all five sentence pairs
for index, pair in enumerate(sentence_pairs, 1):

    english = pair["english"]
    foreign = pair["foreign"]
    alignments = pair["alignments"]

    print("\n" + "=" * 65)
    print(f"SENTENCE PAIR {index}")
    print("=" * 65)

    # Display alignment matrices
    display_alignment(english, foreign, alignments)

    # Extract consistent phrase pairs
    phrases = extract_phrases(
        english,
        foreign,
        alignments
    )

    print("\nExtracted Consistent Phrase Pairs:")

    for e_phrase, f_phrase in phrases:
        print(f"English: {e_phrase:<35} Foreign: {f_phrase}")

    print("\nTotal Phrase Pairs Extracted:", len(phrases))
