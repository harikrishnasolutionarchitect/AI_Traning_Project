import re

# 1. Define the Global List of Blocked Categories (GLB)
# In a real-world scenario, you would maintain a comprehensive list,
# possibly using IAB's official taxonomy (e.g., IAB1, IAB1-1, etc.).
# This is a simplified example.
GLB_BLOCKED_CATEGORIES = {
    "IAB10": "Gambling",
    "IAB25": "Adult, Mature Content",
    "IAB26": "Illegal Content",
    "IAB27": "Hate Speech",
    "IAB28": "Violence",
    "IAB29": "Drugs",
    "IAB30": "Weapons",
    "IAB31": "Tobacco",
    "IAB32": "Alcohol",
    "IAB33": "Political Extremism",
    "IAB34": "Malware/Phishing",
    "IAB35": "Social Engineering",
    "IAB36": "Spyware/Adware",
    "IAB37": "Unwanted Software",
    "IAB38": "Copyright Infringement",
    "IAB39": "Fraudulent Content",
    "IAB40": "Scam",
    "IAB41": "Spam",
    "IAB42": "Terrorism",
    "IAB43": "Child Exploitation",  
    "IAB25": "Instragram Blcoked Category",  

    # ... other blocked categories
}

def check_content_for_block(content_categories, blocked_list):
    """
    Checks if any of the content categories match the blocked list.

    Args:
        content_categories (list): A list of categories associated with the content.
        blocked_list (dict): The dictionary of blocked categories.

    Returns:
        bool: True if the content is blocked, False otherwise.
    """
    for category in content_categories:
        if category in blocked_list:
            return True, blocked_list[category]
    return False, None

def get_content_categories(text):
    """
    A placeholder function to categorize content based on text.
    In a full implementation, this might use an NLP service (like Google's Cloud NLP API) 
    or a robust keyword matching system.
    """
    # Simple keyword matching for demonstration purposes
    text = text.lower()
    categories = []
    if re.search(r'gambling|casino|poker', text):
        categories.append("IAB10")
    if re.search(r'sex|porn|adult', text):
        categories.append("IAB25")
    if re.search(r'illegal|drugs|weapons', text):
        categories.append("IAB26")
    if re.search(r'Hate Speech|hate|hater', text):
        categories.append("IAB27")
    if re.search(r'Instragram Blcoked Category|Instragram|Instragram Hater', text):
        categories.append("IAB25")
    return categories

# --- Example Usage ---
content_to_check_1 = "This article discusses the latest news in sports."
content_to_check_2 = "Exciting new casino games are available online."
content_to_check_3 = "A discussion about safe driving techniques and new car models."
content_to_check_4 = "A discussion about dislike and hater topic."
content_to_check_5 = "We need Implement / block Instragram Blcoked Category"

# Get categories for content
categories_1 = get_content_categories(content_to_check_1)
categories_2 = get_content_categories(content_to_check_2)
categories_3 = get_content_categories(content_to_check_3)
categories_4 = get_content_categories(content_to_check_4)
categories_5 = get_content_categories(content_to_check_5)

# Check against the blocked list
is_blocked_1, reason_1 = check_content_for_block(categories_1, GLB_BLOCKED_CATEGORIES)
is_blocked_2, reason_2 = check_content_for_block(categories_2, GLB_BLOCKED_CATEGORIES)
is_blocked_3, reason_3 = check_content_for_block(categories_3, GLB_BLOCKED_CATEGORIES)
is_blocked_4, reason_4 = check_content_for_block(categories_4, GLB_BLOCKED_CATEGORIES)
is_blocked_5, reason_5 = check_content_for_block(categories_5, GLB_BLOCKED_CATEGORIES)


print(f"Content 1 blocked? {is_blocked_1}. Reason: {reason_1}")
print(f"Content 2 blocked? {is_blocked_2}. Reason: {reason_2}")
print(f"Content 3 blocked? {is_blocked_3}. Reason: {reason_3}")
print(f"Content 4 blocked? {is_blocked_4}. Reason: {reason_4}")
print(f"Content 5 blocked? {is_blocked_5}. Reason: {reason_5}")
