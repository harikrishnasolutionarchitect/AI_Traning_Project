import streamlit as st
import networkx as nx
from streamlit_agraph import agraph, Node, Edge, Config

# Import the graph generation function from the other file
from graph_generator import process_text

st.set_page_config(layout="wide")

def main():
    """Streamlit app for text-to-graph generation."""
    st.title("Text-to-Graph Generator")
    st.markdown("Enter text below to generate a graph of named entities and their relationships.")

    # Text input area
    user_text = st.text_area("Paste your text here:", height=300, help="Supported entities: PERSON, ORG, GPE, etc.")
    
    if st.button("Generate Graph"):
        if user_text:
            st.info("Generating graph...")
            
            # Generate the graph from the input text
            try:
                graph = process_text(user_text)
                
                if graph.number_of_nodes() > 0:
                    st.success(f"Generated a graph with {graph.number_of_nodes()} nodes and {graph.number_of_edges()} edges.")
                    
                    # Prepare nodes and edges for streamlit_agraph
                    nodes = []
                    for node, data in graph.nodes(data=True):
                        nodes.append(Node(id=node, label=node, size=data.get('size', 10)))
                    
                    edges = []
                    for u, v, data in graph.edges(data=True):
                        edges.append(Edge(source=u, target=v, weight=data.get('weight', 1)))

                    # Configure the visualization
                    config = Config(width=1200, height=800, 
                                    directed=False, 
                                    physics=True,
                                    node_drag=True,
                                    fit=True)

                    # Display the graph
                    agraph(nodes=nodes, edges=edges, config=config)

                    st.subheader("Graph details")
                    st.write(f"**Nodes (Entities):** {list(graph.nodes)}")
                    st.write(f"**Edges (Co-occurrences):** {list(graph.edges)}")
                    
                else:
                    st.warning("No named entities found in the text.")
            except Exception as e:
                st.error(f"An error occurred: {e}")
        else:
            st.warning("Please enter some text to generate a graph.")

if __name__ == "__main__":
    main()