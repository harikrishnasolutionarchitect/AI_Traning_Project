# app.py
import streamlit as st
import pandas as pd
from langchain_community.llms import Ollama
import json
import plotly.express as px

# Check if Ollama is running and accessible
try:
    llm = Ollama(model="llama3")  # You can choose another model, like "mistral"
except Exception as e:
    st.error(f"Error connecting to Ollama: {e}. Please ensure Ollama is running.")
    llm = None

def get_insights(df, question):
    """
    Uses the LLM to get instructions for data analysis based on the user's question.
    """
    if llm is None:
        return "LLM not available."

    columns = ", ".join(df.columns)
    prompt = f"""
    You are an expert data analyst. A user has provided an insurance purchase dataset with the following columns: {columns}.
    The user is asking the following question: "{question}".
    Based on this question, generate a JSON object with a plan to analyze the data.
    The plan should specify an operation, such as 'aggregate', 'filter', or 'plot'.
    
    Example for aggregation:
    {{
        "operation": "aggregate",
        "aggregation": "mean",
        "columns": ["age"],
        "groupby": ["region"]
    }}
    
    Example for plotting:
    {{
        "operation": "plot",
        "plot_type": "bar",
        "x": "region",
        "y": "claim_amount"
    }}

    The dataset is loaded into a pandas DataFrame named 'df'. Provide only the JSON object.
    """
    try:
        response = llm.invoke(prompt)
        json_response = json.loads(response)
        return json_response
    except Exception as e:
        return f"Error processing the request: {e}. The LLM might not be able to generate a valid JSON."

def apply_operation(df, instructions):
    """
    Applies the operation from the LLM's JSON output to the dataframe.
    """
    operation = instructions.get("operation")

    if operation == "aggregate":
        groupby_cols = instructions.get("groupby", [])
        agg_func = instructions.get("aggregation", "mean")
        agg_cols = instructions.get("columns", df.select_dtypes(include="number").columns.tolist())
        
        if groupby_cols:
            grouped = df.groupby(groupby_cols)[agg_cols].agg(agg_func)
            return grouped.reset_index()
        else:
            return df[agg_cols].agg(agg_func).to_frame().T
            
    elif operation == "filter":
        # Implement filtering logic based on instructions
        st.warning("Filtering is not yet implemented in this example.")
        return df

    elif operation == "plot":
        plot_type = instructions.get("plot_type")
        x_col = instructions.get("x")
        y_col = instructions.get("y")

        if plot_type == "bar":
            fig = px.bar(df, x=x_col, y=y_col)
            st.plotly_chart(fig)
        elif plot_type == "scatter":
            fig = px.scatter(df, x=x_col, y=y_col)
            st.plotly_chart(fig)
        else:
            st.warning(f"Plot type '{plot_type}' is not supported yet.")
        return None

    else:
        st.error(f"Unsupported operation: {operation}")
        return df

def main():
    """
    Main function to run the Streamlit app.
    """
    st.title("NLP-powered Insurance Data Analysis")
    st.write("Upload an insurance dataset (CSV or Excel) and ask questions about the data.")
    
    uploaded_file = st.file_uploader("Choose a CSV or Excel file", type=["csv", "xlsx"])
    
    if uploaded_file:
        try:
            if uploaded_file.name.endswith('.csv'):
                df = pd.read_csv(uploaded_file)
            else:
                df = pd.read_excel(uploaded_file)
            
            st.write("### Data Preview")
            st.write(df.head())
            
            user_question = st.text_input("Ask a question about your data:")
            
            if user_question:
                st.write("Processing your request...")
                
                with st.spinner('Thinking...'):
                    instructions = get_insights(df, user_question)
                
                if isinstance(instructions, str):
                    st.error(instructions)
                else:
                    st.write("### Analysis Result")
                    result_df = apply_operation(df.copy(), instructions)
                    if result_df is not None:
                        st.write(result_df)
                        
        except Exception as e:
            st.error(f"An error occurred: {e}")

if __name__ == "__main__":
    main()
