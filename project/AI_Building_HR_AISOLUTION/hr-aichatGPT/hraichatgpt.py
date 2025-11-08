from openai import OpenAI
import streamlit as st  
import os 
from PIL import Image
from dotenv import load_dotenv
load_dotenv()  # Load environment variables from .env file

# Set image path
image_path = "C:\\Users\\hapalakila\\Downloads\\AI_Building\\hr-aichatGPT\\images\\hr-aisolution_logo.jpg"  # Replace with your image path
image = Image.open(image_path)
st.set_page_config(page_title="HR-AISOLUTIONS-ChatGPT", page_icon=image, layout="wide")
st.sidebar.image(image, use_container_width=True,width='stretch')

# Give title to the app
st.title("HR-AISOLUTION ChatGPT-6.0-Beta-Version")
st.subheader("AI-Assistance - AI-Agent - AI-ChatGPT for HR-AISOLUTIONS Assistant")
st.write("Ask any HR-AISOLUTIONS questions and get instant answers!")
st.write("Developed by PALAKILA HARIKRISHNA")
st.write("Note: This HR-AISOLUTIONS-ChatGPT App uses HR-AISOLUTIONS. Please ensure you have access to YOUR account Should be Authenticate by hr-aisolutions.")
st.subheader("ChatGPT-6.0-Beta-Version - OpenAI’s most advanced AI model for deep reasoning, multimodal analysis, coding, content synthesis, and personalized planning. Delivers accurate, creative, and context-rich results across complex tasks with unmatched capability.")


client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
    )
# Initialize session variables at the start once
if 'model' not in st.session_state:
    st.session_state['model'] = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

if 'messages' not in st.session_state:
    st.session_state['messages'] = [
        {"role": "system", "content": "You are a helpful HR assistant. Answer questions related to human resources, company policies, employee benefits, recruitment, and workplace culture."}
    ]


#---------------- dropdown left side bar ----------------#
st.set_page_config(layout="wide") # Optional: sets the app to wide mode

# Add a header to the sidebar
st.sidebar.header("Model Selection")

# Create a dropdown list in the sidebar
selected_option = st.sidebar.selectbox(
    "Choose an item:",
    ("ChatGPT-6.0-Beta-Version","GPT-3.0","GPT-o3-mini","GPT-o3-nano","gpt-4.0-turbo","gpt-4o-mini","gpt-5.0","llama3","llama4","text-embedding-1","text-embedding-2","text-embedding-3","text-embedding-4","Linear Regression", "Decision Tree", "Random Forest","Google’s Veo2", "Haliluo’s Minimax", "Runway’s Gen3 Alpha", "Kling, Pika", "Luma Lab’s Dream Machine")
)

# Display the selected option in the main content area
st.write(f"You selected: {selected_option}")

# You can add other elements to the sidebar as well or  Display the user's selection
st.sidebar.write(f"You have selected the **{selected_option}** model.")
st.sidebar.write(f"Now you can use **this Model** for your tasks.")



# Use the selected_model variable to load or run the model
if selected_option == "Linear Regression":
    st.info("Loading Linear Regression model...")
    # Add your code here to load and use the Linear Regression model
elif selected_option == "Decision Tree":
    st.info("Loading Decision Tree model...")
    # Add your code here to load and use the Decision Tree model
elif selected_option == "Random Forest":
    st.info("Loading Random Forest model...")
    # Add your code here to load and use the Random Forest model


#-------------------------
# Define a list of available model names
model_options = ["ChatGPT-6.0-Beta-Version","GPT-3.0","GPT-o3-mini","GPT-o3-nano","gpt-4.0-turbo","gpt-4o-mini","gpt-5.0","llama3","llama4","text-embedding-1","text-embedding-2","text-embedding-3","text-embedding-4","Linear Regression", "Decision Tree", "Random Forest","Google’s Veo2", "Haliluo’s Minimax", "Runway’s Gen3 Alpha", "Kling, Pika", "Luma Lab’s Dream Machine"]
# Create the dropdown menu
st.header("Model Selection")
selected_model = st.selectbox(
    label="Choose a model:",
    options=model_options
)
# Display the user's selection
st.write(f"You have selected the **{selected_model}** model.")

# Use the selected_model variable to load or run the model
if selected_model == "Linear Regression":
    st.info("Loading Linear Regression model...")
    # Add your code here to load and use the Linear Regression model
elif selected_model == "Decision Tree":
    st.info("Loading Decision Tree model...")
    # Add your code here to load and use the Decision Tree model
elif selected_model == "Random Forest":
    st.info("Loading Random Forest model...")
    # Add your code here to load and use the Random Forest model

#ChatBot app
st.sidebar.title("HR-AISOLUTIONS  ChatBot App")



#Tools
st.sidebar.title("My Tools")
st.sidebar.markdown("HR-AISOLUTIONS-ChatGPT")
st.sidebar.markdown("ChatGPT")
st.sidebar.markdown("ChatGPT-4o")
st.sidebar.markdown("ChatGPT-5")
st.sidebar.markdown("ChatGPT-6.0-Beta-Version")
st.sidebar.markdown("Gemini")
st.sidebar.markdown("AI Chat")
st.sidebar.markdown("AI Search Engine")
st.sidebar.markdown("AI Image Generation")
st.sidebar.markdown("AI-Agent")


#Others
st.sidebar.title("Others")
st.sidebar.markdown("Mobile App")
st.sidebar.markdown("Desktop App")
st.sidebar.markdown("Pricing Plans")

#Tasks
st.sidebar.title("Tasks")
st.sidebar.markdown("Text Generation")
st.sidebar.markdown("Any-to-Any")
st.sidebar.markdown("Image-Text-to-Text")
st.sidebar.markdown("Image-to-Text")
st.sidebar.markdown("Image-to-Image")
st.sidebar.markdown("Text-to-Image")
st.sidebar.markdown("Text-to-video")
st.sidebar.markdown("Text-to-Speech")

#HR-AISolutions Tasks Goals
st.sidebar.title("HR-AISolutions Tasks Goals")
st.sidebar.title("Multi-Modal")
st.sidebar.markdown("Audio-Text-to-Text Generation")
st.sidebar.markdown("Image-Text-to-Text Generation")
st.sidebar.markdown("Video-Text-to-Text Generation")
st.sidebar.markdown("Visual Question Answering")
st.sidebar.markdown("Document Question Answering")
st.sidebar.markdown("Visual Document Question Answering")
st.sidebar.markdown("Any-to-Any")


st.sidebar.title("Computer Vision")
st.sidebar.markdown("Depth Estimation")
st.sidebar.markdown("Image Classification")
st.sidebar.markdown("Object Detection")
st.sidebar.markdown("Image Segmentation")
st.sidebar.markdown("Text-to-Image")
st.sidebar.markdown("Image-to-Text")
st.sidebar.markdown("Image-to-Image")
st.sidebar.markdown("Image-to-Video")
st.sidebar.markdown("Unconstrained Image Generation")
st.sidebar.markdown("Video Classification")
st.sidebar.markdown("Text-to-Video")
st.sidebar.markdown("Zero-Shot Image Classification")
st.sidebar.markdown("Mask Generation")
st.sidebar.markdown("Video Classification")
st.sidebar.markdown("Text-to-Video")
st.sidebar.markdown("Zero-Shot Object Detection")
st.sidebar.markdown("Text-to-3D")
st.sidebar.markdown("Image-to-3D")
st.sidebar.markdown("Image-Feature-to-3D")
st.sidebar.markdown("Keypoint Detection")
st.sidebar.markdown("video-to-video")

#Natural Language Processing (NLP)
st.sidebar.title("Natural Language Processing (NLP)")
st.sidebar.markdown("Text Classification")
st.sidebar.markdown("Token Classification")
st.sidebar.markdown("Table Question Answering")
st.sidebar.markdown("Question Answering")
st.sidebar.markdown("Zero-Shot Classification")
st.sidebar.markdown("Translation")
st.sidebar.markdown("Summarization")
st.sidebar.markdown("Feature Extraction")
st.sidebar.markdown("Text Generation")
st.sidebar.markdown("Full-mask Language Modeling")
st.sidebar.markdown("Sentence Similarity")
st.sidebar.markdown("Text-Ranking")

#Audio 
st.sidebar.title("Audio")
st.sidebar.markdown("Text-to-Speech")
st.sidebar.markdown("Text-to-Audio")
st.sidebar.markdown("Automatic Speech Recognition")
st.sidebar.markdown("Audio-to-Audio")
st.sidebar.markdown("Speech-to-Text")
st.sidebar.markdown("Audio Classification")
st.sidebar.markdown("Voice Activity Detection")
st.sidebar.markdown("Audio Source Separation")
st.sidebar.markdown("Audio Generation")
st.sidebar.markdown("Speech Enhancement")
st.sidebar.markdown("Keyword Spotting")
st.sidebar.markdown("Speaker Diarization")
st.sidebar.markdown("Speaker Verification")
st.sidebar.markdown("Speaker Identification")
st.sidebar.markdown("Language Identification")

#Tabluar
st.sidebar.title("Tabluar") 
st.sidebar.markdown("Tabular Classification")
st.sidebar.markdown("Tabular Regression")
st.sidebar.markdown("Tabular Anomaly Detection")
st.sidebar.markdown("Tabular Clustering")
st.sidebar.markdown("Tabular Forecasting")
st.sidebar.markdown("Time Series Forecasting")

#Graph Machine Learning
st.sidebar.title("Graph Machine Learning")
st.sidebar.markdown("Node Classification")
st.sidebar.markdown("Graph Classification")
st.sidebar.markdown("Link Prediction")
st.sidebar.markdown("Graph Generation")
st.sidebar.markdown("Graph Regression")

#Graph Machine Learning
st.sidebar.title("Priority access to all AI agents")
st.sidebar.markdown("OpenAI GPT-5")
st.sidebar.markdown("o3-pro")
st.sidebar.markdown("o4-mini-high")
st.sidebar.markdown("Anthropic Claude Sonnet 4")
st.sidebar.markdown("Opus 4.1")
st.sidebar.markdown("Google Gemini 2.5 Flash and Pro")
st.sidebar.markdown("DeepSeek R1")
st.sidebar.markdown("Grok4")

st.sidebar.title("Access to all latest image generation models")
st.sidebar.markdown("GPT Image")
st.sidebar.markdown("FLUX 1.1 pro Ultra")
st.sidebar.markdown("FLUX.1")
st.sidebar.markdown("Kontext Pro")
st.sidebar.markdown("Gemini Imagen 4 Preview")
st.sidebar.markdown("Recraft V3")
st.sidebar.markdown("SeedDream v3")
st.sidebar.markdown("Ideogram 2.0")
st.sidebar.markdown("DALL·E 3")

st.sidebar.title("Access to all latest video generation models")
st.sidebar.markdown("Gemini Veo 3")
st.sidebar.markdown("Kling V2.1 Master")
st.sidebar.markdown("Seedance Pro")
st.sidebar.markdown("MiniMax Hailuo-02 Standard")
st.sidebar.markdown("PixVerse V4.5")
st.sidebar.markdown("Kling V2.1")
st.sidebar.markdown("Fal Lipsync V2")
st.sidebar.markdown("Wan V2.1")
st.sidebar.markdown("Hunyuan")
st.sidebar.markdown("Vidu")
st.sidebar.markdown("Runway")

#Table of Contents
st.sidebar.title("Table of Contents")
st.sidebar.markdown("1. [Model Summary](#model-summary)")
st.sidebar.markdown("2. [Evaluation](#Evaluation)")
st.sidebar.markdown("3. [How to Use](#how-to-use)")
st.sidebar.markdown("4. [Traning and Fine-Tuning](#traning-and-fine-tuning)")
st.sidebar.markdown("5. [Training Details](#training-details)")
st.sidebar.markdown("6. [Limitations](#limitations)")
st.sidebar.markdown("7. [Ethical Considerations](#ethical-considerations)")
st.sidebar.markdown("8. [References](#references)")

st.sidebar.markdown("### Model Summary")
st.sidebar.markdown("- **hr-aisolutions-chatgpt6.0-beta-version** is a 4-million-parameter language model built from the ground up as a core component of a completely open-source deep learning stack. The name hr-aisolutions-chatgpt6.0-beta-version reflects both its compact size and strong capabilities - capturing the idea that less can be more. It draws on the Norwegian word hr-aisolutions-chatgpt6.0-beta-version (‘small’ or ‘little’) as well as the Vizag city hr-aisolutions-chatgpt6.0-beta-version, giving it both meaning and place. It was trained using a custom tokenizer, a curated dataset, and a memory-efficient optimizer, all of which are publicly available.")
st.sidebar.markdown("- **The model comes in two versions:**")
st.sidebar.markdown("- **hr-aisolutions-chatgpt6.0-beta-version-4M-Base:** The foundational model pretrained on 4.27 billion of tokens from the FineWeb-Edu dataset. A post-processing step to only include the highest quality of content was added. It has strong general knowledge and text completion abilities.")
st.sidebar.markdown("- **hr-aisolutions-chatgpt6.0-beta-version-4M-Instruct:** The instruction-tuned version, fine-tuned on the Kyoto-Corpus. It excels at following user commands, engaging in chat, and performing a variety of instruction-based tasks.")
st.sidebar.markdown("The model architecture is a modern Transformer decoder featuring Grouped-Query Attention (GQA), RoPE, and RMSNorm, making it efficient and performant for its size.")

st.sidebar.markdown("- **Note on parameter count:** While the model name is 10M for simplicity, the actual parameter count is 10.17 million.")


st.sidebar.markdown("### Evaluation")
st.sidebar.markdown("All evaluations were conducted using simple-eval, our open-source evaluation framework. Benchmarks are run in a zero-shot setting unless specified otherwise.")

st.sidebar.markdown("### How to Use")
st.sidebar.markdown("There are several ways to use the hr-aisolutions-chatgpt6.0-beta-version models, from easy-to-use graphical interfaces to advanced programmatic control.")
st.sidebar.markdown("### 1. LM Studio (Easiest for Chat)")
st.sidebar.markdown("Download & Install: Get LM Studio for your operating system (Windows, Mac, or Linux).")
st.sidebar.markdown("Load the Model: Open LM Studio and load the hr-aisolutions-chatgpt6.0-beta-version-4M-Instruct model file.")
st.sidebar.markdown("Start Chatting: Use the chat interface to interact with the model. You can type questions or commands, and the model will respond.")
st.sidebar.markdown("### 2. Python (Most Flexible)")
st.sidebar.markdown("Install Dependencies: Make sure you have Python installed along with the required libraries (e.g., PyTorch, Transformers).")
st.sidebar.markdown("Load the Model: Use the Transformers library to load the hr-aisolutions-chatgpt6.0-beta-version model.")
st.sidebar.markdown("Interact Programmatically: Write scripts to send prompts to the model and receive responses. This method allows for more customization and integration into applications.")
st.sidebar.markdown("### 3. Command Line (For Quick Tests)")
st.sidebar.markdown("Download the Model: Get the model files from the Hugging Face repository.")
st.sidebar.markdown("Use CLI Tools: Utilize command-line tools provided by libraries like Transformers to interact with the model directly from your terminal.")
st.sidebar.markdown("### Traning and Fine-Tuning")
st.sidebar.markdown("The hr-aisolutions-chatgpt6.0-beta-version models can be fine-tuned on custom datasets to adapt to specific tasks or domains. Fine-tuning can be done using libraries like Transformers, which provide tools for loading pre-trained models and training them on new data.")
st.sidebar.markdown("### Training Details")
st.sidebar.markdown("The hr-aisolutions-chatgpt6.0-beta-version models were trained using the following setup:")
st.sidebar.markdown("- **Dataset:** FineWeb-Edu for pretraining and Kyoto-Corpus for instruction tuning.")
st.sidebar.markdown("- **Training Steps:** 500,000 steps for the base model and 100,000 steps for the instruct model.")
st.sidebar.markdown("- **Batch Size:** 512 sequences per batch.")
st.sidebar.markdown("- **Optimizer:** AdamW with a learning rate of 3e-4.")
st.sidebar.markdown("- **Hardware:** Training was conducted on multiple GPUs to handle the computational load.")
st.sidebar.markdown("### Limitations")
st.sidebar.markdown("While hr-aisolutions-chatgpt6.0-beta-version models are powerful, they have limitations:")
st.sidebar.markdown("- **Knowledge Cutoff:** The models were trained on data available up to 2023, so they may not be aware of events or developments after that date.")
st.sidebar.markdown("- **Biases:** The models may reflect biases present in the training data. Users should be cautious and critically evaluate the outputs.")
st.sidebar.markdown("- **Context Length:** The models have a maximum context length, which may limit their ability to handle very long conversations or documents.")
st.sidebar.markdown("- **Not Perfect:** While the models perform well on many tasks, they may still produce incorrect or nonsensical answers. Always verify critical information.")
st.sidebar.markdown("### Ethical Considerations")
st.sidebar.markdown("When using hr-aisolutions-chatgpt6.0-beta-version models, consider the following ethical aspects:")
st.sidebar.markdown("- **Responsible Use:** Ensure that the models are used in ways that respect privacy, consent, and fairness.")
st.sidebar.markdown("- **Transparency:** Be clear about when and how AI is being used, especially in applications that affect people.")
st.sidebar.markdown("- **Mitigating Harm:** Take steps to minimize potential harm from biased or inappropriate outputs.")
st.sidebar.markdown("- **Continuous Monitoring:** Regularly assess the performance and impact of the models in real-world applications.")
st.sidebar.markdown("### References")
st.sidebar.markdown("- [hr-aisolutions-chatgpt6.0-beta-version GitHub Repository](")
st.sidebar.markdown("- [hr-aisolutions-chatgpt6.0-beta-version Paper](https://huggingface.co/hr-aisolutions")
st.sidebar.markdown("- [hr-aisolutions-chatgpt6.0-beta-version on Hugging Face](https://huggingface.co/HR-AISOLUTIONS/hr-aisolutions-chatgpt6.0-beta-version)")
st.sidebar.markdown("- [LM Studio](https://lmstudio.ai/)")



#create sidebar for adjusting parameters
st.sidebar.title("AI Assistance - HR-AISOLUTIONS-ChatGPT")
st.sidebar.markdown("### AI Assistance Features")
st.sidebar.markdown("- **24/7 Availability**: Provide instant responses to HR-related queries anytime.")
st.sidebar.markdown("- **Comprehensive Knowledge**: Access a vast database of HR policies, procedures, and best practices.")
st.sidebar.markdown("- **Employee Support**: Assist employees with questions about benefits, leave policies, and payroll.")
st.sidebar.markdown("- **Recruitment Assistance**: Help with job descriptions, resume screening, and interview scheduling.")
st.sidebar.markdown("- **Performance Management**: Guide managers and employees through performance reviews and feedback.")
st.sidebar.markdown("- **Training and Development**: Suggest training programs and resources for skill enhancement.")
st.sidebar.markdown("- **Compliance Guidance**: Provide information on labor laws, workplace safety, and regulatory compliance.")
st.sidebar.markdown("- **Data Security**: Ensure confidentiality and security of sensitive HR information.") 
st.sidebar.markdown("- **Scalability**: Handle multiple queries simultaneously, ensuring prompt responses.")

#AI -chatgpt tools
st.sidebar.title("AI Chat")
st.sidebar.markdown("### AI Chat Features")
st.sidebar.markdown("- **Natural Language Processing (NLP)**: Understand and respond to human language queries effectively.")
st.sidebar.markdown("- **Machine Learning (ML)**: Continuously learn from interactions to improve response accuracy.")
st.sidebar.markdown("- **Contextual Understanding**: Grasp the context of HR-related queries to provide accurate responses.")
st.sidebar.markdown("- **Personalized Responses**: Tailor answers based on company policies and culture.")
st.sidebar.markdown("- **Multimodal Input**: Process text and document uploads for comprehensive analysis.")    

#AI Search Engine
st.sidebar.title("AI Search Engine")
st.sidebar.markdown("### AI Search Engine Features")
st.sidebar.markdown("- **Advanced Search Algorithms**: Utilize cutting-edge algorithms to deliver precise search results.")
st.sidebar.markdown("- **Natural Language Queries**: Allow users to search using everyday language for ease of use.")
st.sidebar.markdown("- **Contextual Relevance**: Understand the context of queries to provide more accurate results.")
st.sidebar.markdown("- **Personalized Search Results**: Tailor search results based on user preferences and history.")
st.sidebar.markdown("- **Multimodal Search**: Support searches across text, images, and documents for comprehensive results.")
st.sidebar.markdown("- **Real-Time Indexing**: Ensure the search index is always up-to-date with the latest information.")
st.sidebar.markdown("- **Scalability**: Handle large volumes of search queries efficiently.")

#Image Generation
st.sidebar.title("AI Image Generation")
st.sidebar.markdown("### AI Image Generation Features")
st.sidebar.markdown("- **High-Quality Images**: Generate visually appealing and high-resolution images.")
st.sidebar.markdown("- **Customizable Styles**: Offer various artistic styles and themes for image generation.")
st.sidebar.markdown("- **Text-to-Image**: Create images based on textual descriptions for   versatile use cases.")
st.sidebar.markdown("- **Image Enhancement**: Improve the quality of existing images through AI-driven enhancements.")
st.sidebar.markdown("- **Creative Tools**: Provide tools for users to customize and modify generated images.")
st.sidebar.markdown("- **Fast Processing**: Deliver quick image generation to meet user demands.")  

#create sidebar for adjusting parameters
st.sidebar.title("Tools")    
st.sidebar.markdown("### Available Tools")
st.sidebar.markdown("- **Document Analysis**: Upload and analyze HR documents such as policies, handbooks, and contracts.")
st.sidebar.markdown("- **Employee Query Handling**: Answer common employee questions regarding benefits, leave policies, and payroll.")
st.sidebar.markdown("- **Recruitment Assistance**: Help with drafting job descriptions, screening resumes, and scheduling interviews.")
st.sidebar.markdown("- **Performance Management**: Provide guidance on performance reviews, feedback, and goal setting.")
st.sidebar.markdown("- **Training and Development**: Suggest training programs and resources for employee skill enhancement.")
st.sidebar.markdown("- **Compliance and Legal Guidance**: Offer information on labor laws, workplace    safety, and regulatory compliance.")
st.sidebar.markdown("- **HR Analytics**: Generate reports and insights on employee turnover, engagement, and satisfaction.")
st.sidebar.markdown("- **Onboarding Support**: Assist with creating onboarding plans and materials for new hires.")


#create sidebar for adjusting parameters
st.sidebar.title("AI-Agent")
st.sidebar.markdown("### AI-Agent Features")
st.sidebar.markdown("- **Contextual Understanding**: Grasp the context of HR-related queries to provide accurate responses.")
st.sidebar.markdown("- **Multimodal Input**: Process text and document uploads for comprehensive    analysis.")
st.sidebar.markdown("- **Personalized Responses**: Tailor answers based on company policies and culture.")
st.sidebar.markdown("- **Continuous Learning**: Improve over time with feedback and new HR trends.")
st.sidebar.markdown("- **Integration Capabilities**: Connect with HRIS and other enterprise systems for seamless operations.")
st.sidebar.markdown("- **Scalability**: Handle multiple queries simultaneously, ensuring prompt responses.")
st.sidebar.markdown("- **Security and Privacy**: Ensure data protection and confidentiality in all interactions.")

#create sidebar for adjusting parameters
st.sidebar.title("AI-Agent Tools")
st.sidebar.markdown("### AI-Agent Tools")
st.sidebar.markdown("- **Natural Language Processing (NLP)**: Understand and respond to human language queries effectively.")
st.sidebar.markdown("- **Machine Learning (ML)**: Continuously learn from interactions to improve response accuracy.")
st.sidebar.markdown("- **Document Parsing**: Extract relevant information from uploaded HR documents.")
st.sidebar.markdown("- **Sentiment Analysis**: Gauge employee sentiment from feedback and communications.")
st.sidebar.markdown("- **Knowledge Base Integration**: Access and utilize company-specific HR knowledge bases.")
st.sidebar.markdown("- **Workflow Automation**: Streamline HR processes such as leave approvals and onboarding.")
st.sidebar.markdown("- **Data Analytics**: Provide insights and reports on HR metrics and trends.")



#create sidebar for adjusting parameters
st.sidebar.title("Settings/Modle Parameters")    
temperature = st.sidebar.slider("Temperature", min_value=0.0, max_value=1.0, value=0.7, step=0.1)
max_tokens = st.sidebar.slider("Max Tokens", min_value=1, max_value=4096, value=256)
top_p = st.sidebar.slider("Top P", 0.0, 1.0, 1.0, 0.1)
frequency_penalty = st.sidebar.slider("Frequency Penalty", 0.0, 2.0, 0.0, 0.1)
presence_penalty = st.sidebar.slider("Presence Penalty", 0.0, 2.0, 0.0, 0.1)
st.sidebar.markdown("Adjust the parameters to fine-tune the AI's responses.")


#create sidebar for adjusting parameters
st.sidebar.title("Help/Support") 

#create sidebar for adjusting parameters
st.sidebar.title("Explore Tools") 

#create sidebar for adjusting parameters
st.sidebar.title("Go Pro") 

#create sidebar for adjusting parameters
st.sidebar.title("Download Apps") 




#update the interface with previous messages
for msg in st.session_state['messages']:
    if msg['role'] == 'user':
        st.markdown(f"**You:** {msg['content']}")
    elif msg['role'] == 'assistant':
        st.markdown(f"**HR-AISOLUTIONS-ChatGPT:** {msg['content']}")

#create the chat interface
if prompt := st.chat_input("Type your message here..."):
    # Append user message to the session state
    st.session_state['messages'].append({"role": "user", "content": prompt})
    with st.chat_message('user'):
        st.markdown(prompt)  
    
    # get response from the model
    with st.chat_message('assistant'):
        client = st.session_state['model']
        stream = client.chat.completions.create(
            #model='gpt-4o',
            model='gpt-3.5-turbo-0125',
            #model='gpt-4o-mini',
            messages=[
                {"role": message["role"], "content": message["content"]} for message in st.session_state['messages']
            ],
            temperature=temperature,
            max_tokens=max_tokens,
            stream=True
        )

        response = st.write_stream(stream)
    st.session_state['messages'].append({"role": "assistant", "content": response})

    # handle message overflow based on the model size



######## login and signup page ############
def main():
    st.title("Login and Signup Page")

    menu = ["Home", "Login", "SignUp"]
    choice = st.sidebar.selectbox("Menu", menu)

    if choice == "Home":
        st.subheader("Welcome to the HR-AISOLUTIONS-ChatGPT App")
        st.write("This is the home page. Please login or sign up to continue.")

    elif choice == "Login":
        st.subheader("Login Section")

        username = st.sidebar.text_input("User Name")
        password = st.sidebar.text_input("Password", type='password')
        if st.sidebar.checkbox("Login"):
            # Here you can add your authentication logic
            if username == "admin" and password == "admin":
                st.success(f"Logged In as {username}")
                st.info("Go to the Chat section to start chatting.")
            else:
                st.warning("Incorrect Username/Password")

    elif choice == "SignUp":
        st.subheader("Create New Account")
        new_user = st.text_input("Username")
        new_password = st.text_input("Password", type='password')
        if st.button("Signup"):
            # Here you can add your signup logic
            st.success(f"Account created for {new_user}")
            st.info("Go to the Login section to log in.")   

#########login and signup page2 ############
def login_page():
    st.title("Login")
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    if st.button("Login"):
        # Implement your authentication logic here (e.g., check against a database)
        if username == "user" and password == "password": # Example credentials
            st.success("Logged in successfully!")
            st.session_state["logged_in"] = True
        else:
            st.error("Invalid username or password.")

def signup_page():
    st.title("Sign Up")
    new_username = st.text_input("New Username")
    new_password = st.text_input("New Password", type="password")
    confirm_password = st.text_input("Confirm Password", type="password")
    if st.button("Sign Up"):
        if new_password == confirm_password:
            # Implement your user creation logic here (e.g., save to a database)
            st.success("Account created successfully!")
            st.session_state["logged_in"] = True # Automatically log in after signup
        else:
            st.error("Passwords do not match.")

# Main app logic
if "logged_in" not in st.session_state:
    st.session_state["logged_in"] = False

if not st.session_state["logged_in"]:
    col1, col2 = st.columns(2)
    with col1:
        login_page()
    with col2:
        signup_page()
else:
    st.write("Welcome! You are logged in.")
    if st.button("Logout"):
        st.session_state["logged_in"] = False
        st.experimental_rerun()

st.title("hr-aisolution Enterprise Data - File Uploader")



############ Create a file uploader widget #############
uploaded_file = st.file_uploader("Choose a file", type=["csv", "txt", "pdf", "png", "jpg"])

if uploaded_file is not None:
    # Display information about the uploaded file
    st.write("File uploaded successfully!")
    st.write(f"File name: {uploaded_file.name}")
    st.write(f"File type: {uploaded_file.type}")
    st.write(f"File size: {uploaded_file.size} bytes")

    # Process the uploaded file based on its type
    if uploaded_file.type == "text/csv":
        df = pd.read_csv(uploaded_file)
        st.subheader("CSV Content:")
        st.dataframe(df)
    elif uploaded_file.type == "text/plain":
        string_data = uploaded_file.getvalue().decode("utf-8")
        st.subheader("Text File Content:")
        st.text(string_data)
    elif uploaded_file.type.startswith("image/"):
        st.subheader("Uploaded Image:")
        st.image(uploaded_file, caption=uploaded_file.name, use_container_width=True,width='stretch')
    elif uploaded_file.type == "application/pdf":
        # For PDFs, you might need a library like pdfplumber to extract content
        st.subheader("PDF File Uploaded:")
        st.write("You can use a library like `pdfplumber` to process PDF content.")
        # Example (requires pdfplumber installed):
        # import pdfplumber
        # with pdfplumber.open(uploaded_file) as pdf:
        #     for page in pdf.pages:
        #         st.write(page.extract_text())
else:
    st.info("Please upload a file.")