import streamlit as st

# Custom CSS for the cards
st.markdown("""
<style>
.card {
    box-shadow: 0 4px 8px 0 rgba(0,0,0,0.2);
    transition: 0.3s;
    width: 100%;
    border-radius: 10px;
    margin-bottom: 20px;
    background-color: #f8f9fa;
    color: #333;
    overflow: hidden;
}

.card:hover {
    box-shadow: 0 8px 16px 0 rgba(0,0,0,0.2);
}

.card-content {
    padding: 15px;
}

.card-image {
    width: 100%;
    height: 150px;
    object-fit: cover;
    border-top-left-radius: 10px;
    border-top-right-radius: 10px;
}

.card-title {
    font-size: 1.25rem;
    font-weight: bold;
    margin-bottom: 5px;
}

.card-text {
    font-size: 0.9rem;
    margin-bottom: 10px;
}

.card-link {
    text-decoration: none;
    color: #007bff;
}

.card-link:hover {
    text-decoration: underline;
}

.card-icons {
    display: flex;
    gap: 10px;
    margin-top: 10px;
}

.card-icon {
    font-size: 1.2rem;
}
</style>
""", unsafe_allow_html=True)


st.write("""
# HR-AISOLUTION
# Banking Invest Application 
# Hello *Investors!*
""")
# Data for the cards
cards_data = [
    {
        "image": "https://images.unsplash.com/photo-1542281286-9a0837f4202c?ixlib=rb-1.2.1&auto=format&fit=crop&w=800&q=80",
        "title": f"Agent {i+1}",
        "text": f"This is the description for custom card number {i+1}. It can contain details about the item or project.",
        "link": "https://streamlit.io/",
        "icon1": "fa-solid fa-star",
        "icon2": "fa-solid fa-code"
    } for i in range(30)
]

# Display the cards in a grid
cols = st.columns(3) # Create 3 columns for a grid layout

for i, card_data in enumerate(cards_data):
    col = cols[i % 3] # Distribute cards across the columns
    
    with col:
        st.markdown(f"""
        <div class="card">
            <img class="card-image" src="{card_data['image']}" alt="Card Image">
            <div class="card-content">
                <div class="card-title">{card_data['title']}</div>
                <div class="card-text">{card_data['text']}</div>
                <a href="{card_data['link']}" class="card-link" target="_blank">View more</a>
                <div class="card-icons">
                    <i class="{card_data['icon1']}"></i>
                    <i class="{card_data['icon2']}"></i>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

st.markdown('<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">', unsafe_allow_html=True)

import streamlit as st

# Include Font Awesome for icons
st.markdown('<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">', unsafe_allow_html=True)

# Custom CSS for the cards
st.markdown("""
<style>
.card {
    box-shadow: 0 4px 8px 0 rgba(0,0,0,0.2);
    transition: 0.3s;
    width: 100%;
    border-radius: 10px;
    margin-bottom: 20px;
    background-color: #f8f9fa;
    color: #333;
    overflow: hidden;
}

.card:hover {
    box-shadow: 0 8px 16px 0 rgba(0,0,0,0.2);
}

.card-content {
    padding: 15px;
}

.card-image {
    width: 100%;
    height: 150px;
    object-fit: cover;
    border-top-left-radius: 10px;
    border-top-right-radius: 10px;
}

.card-title {
    font-size: 1.25rem;
    font-weight: bold;
    margin-bottom: 5px;
}

.card-text {
    font-size: 0.9rem;
    margin-bottom: 10px;
}

.card-link {
    text-decoration: none;
    color: #007bff;
}

.card-link:hover {
    text-decoration: underline;
}

.card-icons {
    display: flex;
    gap: 10px;
    margin-top: 10px;
}

.card-icon {
    font-size: 1.2rem;
}
</style>
""", unsafe_allow_html=True)

# Data for the cards
cards_data = [
    {
        "image": "https://images.unsplash.com/photo-1542281286-9a0837f4202c?ixlib=rb-1.2.1&auto=format&fit=crop&w=800&q=80",
        "title": f"Card {i+1}",
        "text": f"This is the description for custom card number {i+1}. It can contain details about the item or project.",
        "link": "https://streamlit.io/",
        "icon1": "fa-solid fa-star",
        "icon2": "fa-solid fa-code"
    } for i in range(30)
]

# Display the cards in a grid
cols = st.columns(3) # Create 3 columns for a grid layout

for i, card_data in enumerate(cards_data):
    col = cols[i % 3] # Distribute cards across the columns
    
    with col:
        st.markdown(f"""
        <div class="card">
            <img class="card-image" src="{card_data['image']}" alt="Card Image">
            <div class="card-content">
                <div class="card-title">{card_data['title']}</div>
                <div class="card-text">{card_data['text']}</div>
                <a href="{card_data['link']}" class="card-link" target="_blank">View more</a>
                <div class="card-icons">
                    <i class="{card_data['icon1']}"></i>
                    <i class="{card_data['icon2']}"></i>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
