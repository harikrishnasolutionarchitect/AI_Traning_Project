#################################################
#AI - Stack [ ML, DL, NN, AI Agent ]
#################################################

##Text Based -->>

#openpyxl --- xlsx
words     --- scikit-learn (sklearn)




from sklearn.feature_extraction.text import TfidfVectorizer

# We're converting Text into Vectors 
# Sample corpus of documents
corpus = [
     'The cat sat on the mat.',
    'The dog barked at the cat.',
    'A cat and a dog are pets.',
    'I love my pet dog.' 
    'this is a sample text to convert to vector',
    'another example of text data for vectorization'
]
#

# Initialize TfidfVectorizer
vectorizer = TfidfVectorizer()

# Fit and transform the corpus
tfidf_matrix = vectorizer.fit_transform(corpus)

# Print the feature names (vocabulary)
print("HR-AISOLUTIONS - Vocabulary:", vectorizer.get_feature_names_out())

# Print the TF-IDF matrix (as an array for easy viewing)
print("\nTF-IDF Matrix:\n", tfidf_matrix.toarray())


