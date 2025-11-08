#######################
from sklearn.feature_extraction.text import TfidfVectorizer

##############################
# We're converting Text into Vectors 

# Sample corpus of documents
corpus = [
     'The cat sat on the mat.',
    'The dog barked at the cat.',
    'A cat and a dog are pets.',
    'I love my pet dog.' 
    'this is a sample text to convert to vector',
    'another example of text data for vectorization'
    'we have started textbase - vectorization project -- @HR-AISOLUTIONS'
    'uday where are you ..???'
    'AKP'
    'Vizag'
    'mumbai'
    'Bangalore'
    'Hyderabad'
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
##############################

print()



#llm = llm.(chat_model="gpt-3.5-turbo", temperature=0)
