# AI-Driven Manufacturing Analytics - System Architecture

```mermaid
flowchart TB

%% =========================
%% DATA SOURCE
%% =========================
A["🏭 Manufacturing Plant<br/>Dry Blend Material Handling System"]

B["📄 Production Dataset (CSV)<br/>1000 Rows | 22 Columns"]

A --> B

%% =========================
%% DATA ENGINEERING
%% =========================
subgraph P1["📊 Part 1 - Data Engineering & SQL"]

C["Load Dataset"]

D["Data Cleaning
• Missing Values
• Duplicate Removal
• Data Validation"]

E["Feature Engineering"]

F["SQLite Database"]

G["SQL Analysis"]

H["Exploratory Data Analysis (EDA)
• Distribution
• Correlation
• Batch Analysis
• Downtime Analysis"]

C --> D
D --> E
E --> F
F --> G
G --> H

end

B --> C

%% =========================
%% MACHINE LEARNING
%% =========================
subgraph P2["🤖 Part 2 - Machine Learning"]

I["Train/Test Split"]

J["Data Preprocessing
• Encoding
• Scaling
• Pipeline"]

K["Model Training"]

L["Logistic Regression"]

M["Decision Tree"]

N["Random Forest"]

O["Model Evaluation
Accuracy
Precision
Recall
F1 Score"]

P["Best Model
model.pkl"]

I --> J
J --> K

K --> L
K --> M
K --> N

L --> O
M --> O
N --> O

O --> P

end

H --> I

%% =========================
%% FLASK
%% =========================
subgraph P3["🌐 Part 3 - Flask Deployment"]

Q["Flask Web Application"]

R["User Input"]

S["Prediction Engine"]

T["Prediction Result"]

Q --> R
R --> S
P --> S
S --> T

end

P --> Q

%% =========================
%% GENERATIVE AI
%% =========================
subgraph P4["🧠 Part 4 - Generative AI (RAG)"]

U["Manufacturing SOP"]

V["Document Loader"]

W["Text Splitter"]

X["Embeddings"]

Y["FAISS Vector Database"]

Z["LangChain"]

AA["Google Gemini"]

AB["Manufacturing AI Assistant"]

U --> V
V --> W
W --> X
X --> Y
Y --> Z
Z --> AA
AA --> T
AA --> AA
AA --> Z
Z --> AA
Z --> AA
AA --> Z
AA --> AA
AA --> AA
AA --> AA
AA --> AA
AA --> AA
AA --> AA
AA --> AA
Z --> AA
AA --> Z
Z --> AA
AA --> AA
AA --> Z
AA --> AA
AA --> Z
AA --> AA
AA --> AA
AA --> AA
AA --> AA
Z --> AA
AA --> AA
AA --> Z
AA --> AA
Z --> AA
AA --> AA
AA --> Z
AA --> AA
AA --> Z
AA --> AA
AA --> AA
AA --> AA
AA --> AA
Z --> AA
AA --> Gemini
```

Oops—replace the last section with this correct ending:

```mermaid
flowchart LR

U["📘 Manufacturing SOP"] --> V["Document Loader"]
V --> W["Text Splitter"]
W --> X["Embeddings"]
X --> Y["FAISS Vector Database"]
Y --> Z["LangChain Retriever"]
Z --> AA["Google Gemini LLM"]
AA --> AB["💬 AI Manufacturing Assistant"]
```

---

## Final Output

```text
Manufacturing Dataset
        │
        ▼
Data Engineering & SQL
        │
        ▼
Exploratory Data Analysis
        │
        ▼
Machine Learning Models
        │
        ▼
Best Model (model.pkl)
        │
        ├──────────────► Flask Web Application
        │
        └──────────────► Generative AI (LangChain + FAISS + Gemini)
                            │
                            ▼
              AI-Driven Manufacturing Analytics System
```