# NexusGate: Enterprise AI Proxy & Cost Optimizer

NexusGate is a platform-agnostic enterprise Python gateway designed to stand between clients and LLM endpoints. It cuts API processing spending while establishing localized boundary defense controls.

[ Company Employee / Client App ]
│
▼ (Sends HTTP POST Request to /v1/chat/completions)
┌────────────────────────────────────────────────────────────────────────┐
│                      NEXUSGATE PROXY GATEWAY                           │
│                                                                        │
│  1. 🛡️ INGRESS & GUARDRAIL LAYER (app/security/guardrail.py)          │
│     Converts prompt to vector; queries ChromaDB for bad intent.         │
│     ├── Threat Detected  ──> [BLOCK: HTTP 400 Bad Request]             │
│     └── Clear Traffic    ──> [Proceed to Router]                       │
│                                                                        │
│  2. 🔀 DYNAMIC PATH ROUTER (app/router/engine.py)                      │
│     Evaluates prompt token count against threshold (e.g., 150 tokens). │
│     ├── Short / Low Complexity ──> Route to Cheap Model (Claude Haiku) │
│     └── Long / High Complexity ──> Route to Premium Model (GPT-4o)      │
└────────────────────────────────────────────────────────────────────────┘
│
▼ (Optimized & Protected Network Delivery via LiteLLM)
[ Cloud AI Providers ] ──> (Returns response back through Proxy)


## ⚡ Core Operational Flow
1. **Ingress Interception:** Validates requests against OpenAI chat-completion structural formats using FastAPI.
2. **Vector Filtering Guardrail:** Prompt targets are converted into structural geometric vectors and compared against enterprise prompt-injection patterns in an in-memory instance of ChromaDB. 
3. **Dynamic Path Calculation:** Safely evaluated parameters are checked for token length density and intent identifiers to automatically toggle standard requests to cheap models (`Claude Haiku`) or premium models (`GPT-4o`).

## 🛠️ Execution & Deployment Quick-Start
Ensure you populate your system keys prior to launching the server:

Follow these sequential steps to set up, execute, and verify the gateway environment locally.

### 1. System Prerequisites
Ensure you have **Python 3.10 or higher** installed on your operating system.

### 2. Environment Setup
Clone your workspace repository, initialize a clean Python virtual environment, and activate it:

```bash
# Navigate to the project root folder
cd NexusGate-Enterprise-AI-Proxy-Cost-Optimizer

# Create the virtual environment
python -m venv .venv

# Activate the virtual environment
# On Windows (PowerShell):
.venv\Scripts\Activate.ps1
# On Windows (Command Prompt):
.venv\Scripts\activate.bat
# On macOS/Linux:
source .venv/bin/activate
3. Dependency Installation
Install the necessary package versions listed in your requirements directory:

Bash
pip install -r requirements.txt
4. Configuration Matrix Setup
Create a config.yaml file in the project root directory (alongside your app/ folder) and define your baseline parameters:

YAML
routing:
  models:
    cheap: "anthropic/claude-3-haiku-20240307"
    premium: "openai/gpt-4o"
  constraints:
    complexity_threshold_tokens: 150

security:
  guardrails:
    injection_threshold: 0.85
Export your secure cloud provider API credentials to your runtime environment:

Bash
# Windows PowerShell:
$env:OPENAI_API_KEY="sk-..."
$env:ANTHROPIC_API_KEY="sk-ant-..."

# Linux / macOS / Git Bash:
export OPENAI_API_KEY="sk-..."
export ANTHROPIC_API_KEY="sk-ant-..."
🚀 Running and Verifying the Project
Phase A: Execute Automated Testing Matrix
Before starting the network host worker process, run the self-contained test suite package to verify systemic stability across routing layers and threat guardrails:

Bash
python -m pytest -v tests/test_gateway.py
Phase B: Launch the ASGI Proxy Gateway Server
Fire up the local network gateway stack worker instance via uvicorn:

Bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
Access the interactive API documentation catalog node at: http://localhost:8000/docs

Check the proxy health node structure using a browser or curl tool directly at: http://localhost:8000/health

