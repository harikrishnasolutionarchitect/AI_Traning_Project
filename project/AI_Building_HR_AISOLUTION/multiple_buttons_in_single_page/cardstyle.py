import streamlit as st

def set_card_style():
    st.markdown(
        """
        <style>
        .custom-card {
            border: 1px solid #e6e6e6;
            border-radius: 10px;
            box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
            padding: 20px;
            margin-bottom: 20px;
            transition: all 0.3s ease-in-out;
        }
        .custom-card:hover {
            box-shadow: 0 8px 16px rgba(0, 0, 0, 0.2);
            transform: translateY(-5px);
        }
        .icon {
            font-size: 24px;
            margin-right: 10px;
        }
        .card-link {
            text-decoration: none;
            color: #1a73e8;
        }
        .card-link:hover {
            text-decoration: underline;
        }
        </style>
        """,
        unsafe_allow_html=True
    )

card_content = [
    {
        "title": "The Fan of OG",
        "text": "This is the first custom card. It contains some descriptive text about the content.",
        "image": "https://placekitten.com/300/200",
        "link": "https://www.streamlit.io/",
        "link_text": "Visit Streamlit",
        "icon": ":material/filter_drama:",
    },
    {
        "title": "Bharat AI Agent Mission",
        "text": "The second card showcases a different layout. Notice the image and the link.",
        "image": "https://placekitten.com/300/201",
        "link": "https://docs.streamlit.io/",
        "link_text": "Streamlit Docs",
        "icon": ":material/auto_stories:",
    },
    {
        "title": "Navya GPT",
        "text": "This card focuses on the icons and text. You can use any Material Symbol icon.",
        "image": "https://placekitten.com/300/202",
        "link": "https://fonts.google.com/icons",
        "link_text": "Google Icons",
        "icon": ":material/palette:",
    },
]

# Call the function to apply the custom CSS
set_card_style()

st.title("Multiple Custom Boxes Example")

# Create columns for the layout
cols = st.columns(3)

# Iterate through the content and populate the cards
for i, content in enumerate(card_content):
    with cols[i]:
        with st.container(border=True):
            st.markdown(f'<div class="custom-card">', unsafe_allow_html=True)

            # Display icon and title
            st.markdown(
                f"""
                <div style="display: flex; align-items: center;">
                    <span class="icon">{content["icon"]}</span>
                    <h4 style="margin: 0; padding: 0;">{content["title"]}</h4>
                </div>
                """,
                unsafe_allow_html=True,
            )

            # Display image
            st.image(content["image"], use_container_width=True)

            # Display text
            st.write(content["text"])

            # Display link
            st.markdown(
                f'<a class="card-link" href="{content["link"]}" target="_blank">{content["link_text"]}</a>',
                unsafe_allow_html=True,
            )

            st.markdown('</div>', unsafe_allow_html=True)

