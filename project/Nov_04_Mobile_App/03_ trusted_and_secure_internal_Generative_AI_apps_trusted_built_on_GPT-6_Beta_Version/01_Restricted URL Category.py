import streamlit as st
import requests

st.title("URL Category Checker")

# --- Function to get URL category (Conceptual/Placeholder) ---
def get_url_category(url):
    """
    This function should be replaced with actual logic for URL categorization.
    Options:
    1. Use a third-party API (e.g., Webroot, FortiGuard, custom service).
    2. Use a local simple domain/keyword check.
    3. Use a local ML model (more complex).
    """
    # Placeholder Logic: Define some "restricted" categories and check manually
    restricted_domains = ["example-malware.com", "phishing-site.org"]
    restricted_keywords = ["gambling", "adult"]
    
    # Simple check for demo purposes
    if any(domain in url for domain in restricted_domains):
        return "Malware/Phishing"
    elif any(keyword in url for keyword in restricted_keywords):
        return "Restricted Content"
    else:
        # In a real app, an API would return the actual category (e.g., "News", "Social Media")
        return "General/Allowed"

# --- Streamlit UI ---
user_url = st.text_input("Enter a URL to check (e.g., https://www.google.com or example-malware.com)")

if user_url:
    # Basic input validation to ensure it looks like a URL
    if not user_url.startswith("http"):
        user_url = "https://" + user_url

    st.write(f"Checking URL: {user_url}")

    # Determine the category
    category = get_url_category(user_url)

    # Apply restriction logic
    if category in ["Malware/Phishing", "Restricted Content"]:
        st.error(f"Access to this URL is **blocked**. Category: **{category}**")
    else:
        st.success(f"Access to this URL is **allowed**. Category: **{category}**")

