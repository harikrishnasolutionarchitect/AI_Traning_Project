import streamlit as st

# --- Custom CSS for animated, colored cards ---
def add_custom_css():
    st.markdown("""
        <style>
            /* Main container for the cards */
            .category-card {
                position: relative;
                border-radius: 12px;
                padding: 20px;
                margin-bottom: 20px;
                box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
                transition: transform 0.3s ease-in-out, box-shadow 0.3s ease-in-out;
                overflow: hidden;
            }

            /* Hover effect for the cards */
            .category-card:hover {
                transform: translateY(-10px) scale(1.02);
                box-shadow: 0 8px 16px rgba(0, 0, 0, 0.2);
            }

            /* Card background colors */
            .card-green { background-color: #e8f5e9; border: 2px solid #4caf50; }
            .card-blue { background-color: #e3f2fd; border: 2px solid #2196f3; }
            .card-purple { background-color: #f3e5f5; border: 2px solid #9c27b0; }

            /* Optional: Style for the title within the card */
            .category-card h3 {
                color: #333;
            }
        </style>
    """, unsafe_allow_html=True)

# Call the function to inject CSS at the start of your app
add_custom_css()

# --- Streamlit App Layout ---

st.title("Product Categories with Animated Cards 📦")

st.markdown("Explore our featured product categories with beautiful, animated cards. Hover over a card to see the effect!")

# Create a layout with three columns
col1, col2, col3 = st.columns(3)

# --- Category 1: with custom box and animation ---
with col1:
    # Use the container with a specific key and CSS class
    with st.container(key="card_1"):
        st.markdown(
            '<div class="category-card card-green">'
            '<h3>Electronics</h3>'
            '<p>Discover the latest gadgets and technology.</p>'
            '</div>', 
            unsafe_allow_html=True
        )

# --- Category 2: with custom box and animation ---
with col2:
    with st.container(key="card_2"):
        st.markdown(
            '<div class="category-card card-blue">'
            '<h3>Home Goods</h3>'
            '<p>Find everything you need for your home.</p>'
            '</div>', 
            unsafe_allow_html=True
        )

# --- Category 3: with custom box and animation ---
with col3:
    with st.container(key="card_3"):
        st.markdown(
            '<div class="category-card card-purple">'
            '<h3>Apparel</h3>'
            '<p>Browse the newest fashion trends.</p>'
            '</div>', 
            unsafe_allow_html=True
        )

st.write("---")
st.write("You can replace the text and add images or other components inside the `st.markdown` block to further customize your cards.")
