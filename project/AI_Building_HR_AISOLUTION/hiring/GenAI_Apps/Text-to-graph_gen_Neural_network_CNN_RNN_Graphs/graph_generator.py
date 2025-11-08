import networkx as nx
import spacy
from collections import defaultdict
import streamlit as st
from PIL import Image

# Load the spaCy model once to avoid reloading on every Streamlit rerun
@st.cache_resource
def load_model():
    return spacy.load("en_core_web_sm")

# Set image path
#image_path = "C:\\Users\\hapalakila\\Downloads\\AI_Building\\hr-aichatGPT\\images\\hr-aisolution_logo.jpg"  # Replace with your image path
image_path = "C:\\Users\\hapalakila\\Downloads\\AI_Building\\hiring\\GenAI_Apps\\Text-to-graph_gen_Neural_network_CNN_RNN_Graphs\\images\\hr-aisolution_logo.jpg"
image = Image.open(image_path)
st.set_page_config(page_title="HR-AISOLUTIONS-ChatGPT", page_icon=image, layout="wide")
st.sidebar.image(image, use_container_width=True,width='stretch')


##########

# Give title to the app
st.title("HR-AISOLUTION Neural Networks - CNN - RNN - LSTM - GAN - TRANSFORMERS - GPT - BERT - AI-ML-DL-NLP")
st.subheader("AI-CNN-RNN  for HR-AISOLUTIONS Assistant")
st.write("Ask any HR-AISOLUTIONS questions and get instant answers!")
st.write("Developed by PALAKILA HARIKRISHNA")
st.write("Note: This HR-AISOLUTIONS-Neural Networks Application uses for HR-AISOLUTIONS. Please ensure you have access to YOUR account Should be Authenticate by hr-aisolutions.")
st.subheader("Neural Networks - OpenAI’s most advanced AI model for CNN - RNN - LSTM - GAN - TRANSFORMERS - GPT - BERT - AI-ML-DL-NLP- deep reasoning, multimodal analysis, coding, content synthesis, and personalized planning. Delivers accurate, creative, and context-rich results across complex tasks with unmatched capability.")

#has been working as AI-Architect-HARIKRISHNA-PALAKILA,
#Elon Musk is a prominent figure in artificial intelligence (AI), having co-founded the neurotechnology company Neuralink to integrate the brain with AI, and was a founding member of OpenAI before leaving in 2018. He founded xAI in 2023 to develop AI and create the chatbot Grok, and is involved in the creation of the Optimus humanoid robot by Tesla. Musk has also advocated for AI regulation and signed an open letter calling for a moratorium on more powerful AI systems. 

###########
def process_text(text):
    """Processes text to extract named entities and their co-occurrence."""
    nlp = load_model()
    doc = nlp(text)

    # Dictionary to hold the entities and their counts
    entities = defaultdict(int)
    # Dictionary to hold co-occurrences of entities
    entity_pairs = defaultdict(int)
    
    # Extract entities and count their occurrences
    for ent in doc.ents:
        entities[ent.text] += 1
    
    # Check for co-occurrence within sentences
    for sentence in doc.sents:
        sentence_entities = sorted([ent.text for ent in sentence.ents])
        for i in range(len(sentence_entities)):
            for j in range(i + 1, len(sentence_entities)):
                ent1 = sentence_entities[i]
                ent2 = sentence_entities[j]
                # Ensure the same pair is always processed consistently
                pair = tuple(sorted((ent1, ent2)))
                entity_pairs[pair] += 1

    # Create a NetworkX graph
    graph = nx.Graph()

    # Add nodes (entities) and their sizes
    for entity, count in entities.items():
        # Scale the size for better visualization
        graph.add_node(entity, size=count * 10)

    # Add edges (co-occurrences) and their weights
    for (ent1, ent2), weight in entity_pairs.items():
        if graph.has_node(ent1) and graph.has_node(ent2):
            graph.add_edge(ent1, ent2, weight=weight)
            
    return graph