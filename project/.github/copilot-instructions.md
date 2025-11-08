# AI Assistant Instructions for AI_Basic_Project

## Project Overview
This is a comprehensive AI/ML project workspace containing multiple specialized modules for different aspects of AI development, from basic Python concepts to advanced AI implementations.

# AI Assistant Instructions for AI_Basic_Project

## Project Overview
This is a comprehensive AI/ML project workspace containing multiple specialized modules for different aspects of AI development, from basic Python concepts to advanced AI implementations.

## Key Components and Architecture

### Core Module Structure
- `00_Python_basic_releated_to_AI/`: Foundation Python concepts and AI basics
- `01_text_base/`: Text processing and data management
- `02_image_processing/`: Image processing with different database integrations
- `03_video_processing/`: Video processing and enhancement
- `04_machine_Learning_List_of_algorithms_and_Models/`: ML algorithm implementations
- `05_AI_Voice_chatbot/`: Voice-based chatbot implementations
- `06_LLM_Reasioning/` through `30_MCP_Client_Server/`: Specialized AI applications

### Critical Integration Points
1. **Database Connections**: 
   - PostgreSQL for image processing (`02_image_processing/01_image_process_with_DB_postgreSQL/`)
   - MongoDB for unsupervised learning (`02_image_processing_with_unsupervisor_with_MongoDB/`)
   - ChromaDB for vector storage (`03_Image_prcessing_using_ChromaDB/`)

2. **Model Management**:
   - Models are typically saved as `.h5` files (Keras) or `.pkl` files
   - Use appropriate framework-specific loading mechanisms (TensorFlow/PyTorch)

## Development Workflows

### Setting Up ML Projects
1. Install required dependencies:
   ```python
   numpy, pandas, keras, tensorflow, pytorch, lightgbm, plotly, spacy, xgboost
   ```

2. Standard project structure:
   ```
   project/
   ├── data/          # Data files
   ├── models/        # Saved models
   ├── src/           # Source code
   └── requirements.txt
   ```

### Data Processing Pipeline
1. Data ingestion (see `01_text_base/dataframe_for_hr_ais.py` for examples)
2. Preprocessing 
3. Model training
4. Evaluation
5. Deployment (typically using Streamlit or FastAPI)

## Project-Specific Patterns

### Machine Learning Models
- Default location: `04_machine_Learning_List_of_algorithms_and_Models/`
- Follow the established naming convention in subdirectories (e.g., `00_linear_regression_model/`)
- Include both training and inference code

### Agent-Based Systems
- Reference architecture in `19_AI_Agentic/`
- Use CrewAI for multi-agent systems
- Follow the system prompt pattern in HANA AI Assistant for agent interactions

### UI Development
Standard stack:
```python
import streamlit as st
# For ML projects, typical structure:
def user_input():
    # Input collection
    return pd.DataFrame([[feature_1, feature_2, ...]])

if st.button("Predict"):
    prediction = model.predict(input_df)
```

## Common Gotchas and Best Practices
1. Always configure Python environment before running code:
   - Use virtual environments per project
   - Install from `requirements.txt`

2. Data handling:
   - Use pandas for structured data
   - NumPy for numerical computations
   - PIL/OpenCV for image processing

3. Model deployment:
   - Containerize using Docker when possible
   - Use environment variables for configuration
   - Include proper error handling and logging

## Enabling MCP / Azure "coding-agent" in this workspace

Quick summary: this repo includes MCP (multi-component protocol) client/server material under
`30_MCP_Client_Server_AI_Base_Applications_Implementaiton/`. Azure MCP (the "coding-agent" flow)
is configured using the Azure Developer CLI (`azd`). The canonical setup step is:

  - Run `azd coding-agent config` in the project root to configure the coding-agent for this repo.

Prerequisites:
  - Install Azure Developer CLI (`azd`). See https://learn.microsoft.com/azure/developer/ for install steps.
  - Sign in with `az login` and ensure you have access to the correct Azure tenant/subscription.
  - From a permissions perspective you need rights to register application/config in the subscription (ask your cloud admin if unsure).

Recommended VS Code steps (manual):
  1. Install the "Azure Developer CLI" and "Azure Account" extensions in VS Code.
 2. Open this repository folder in VS Code and open an integrated terminal (PowerShell on Windows).
 3. Run the command below from the project root:

```powershell
# ensure azd is on PATH; then run:
azd coding-agent config
```

What that does:
  - Creates local coding-agent configuration for this repository and wires the workspace to Azure MCP services.
  - It may prompt for tenant/subscription selection and write config files to the repository (follow prompts).

Where to look afterwards:
  - `30_MCP_Client_Server_AI_Base_Applications_Implementaiton/` — contains MCP client/server examples and expected runtime files.
  - If `azd coding-agent config` adds files, check for a new `.azure/` or similar config directory in the repo root.

Troubleshooting notes:
  - If `azd` is not available: install from the Azure Dev CLI docs and reopen the terminal.
  - If tenant access is blocked (policy): switch tenant or ask your subscription admin; the VS Code message about disabled access is expected in restricted tenants.
  - After configuration, restart VS Code so any recommended extensions or workspace settings are picked up.

If you want, I can run the checklist next: verify `azd` is installed on your machine (I will show the command to run), or add a short `README-mcp.md` in the `30_MCP_Client_Server_AI_Base_Applications_Implementaiton/` folder with exact follow-up commands.