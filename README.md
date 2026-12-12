# Local AI Customer Review Analyzer

A lightweight web application built with **Streamlit** and **Ollama** that analyzes customer reviews locally using **Llama 3.2**, extracts sentiment and issue categories, and automatically logs the results into an Excel spreadsheet.

## Features

- **100% Local AI Inference:** Uses Ollama (`llama3.2`) so customer data stays private on your machine with zero API costs.
- **Automated Classification:** Identifies review sentiment (`Positive`, `Negative`, `Neutral`), categorizes issues (Product Quality, Delivery Speed, Customer Service, Pricing, Other), and generates a concise one-sentence summary.
- **Excel Logging:** Automatically appends every analyzed review with a timestamp to `customer_reviews_log.xlsx`.
- **Built-in Log Viewer:** Inspect stored review history directly inside the web interface.

## Prerequisites

1. **Python 3.9+** installed on your system.
2. **Ollama** installed and running. Download it from [ollama.com](https://ollama.com).
3. Pull the `llama3.2` model via terminal:
   ```
   
   ollama pull llama3.2
   
## Installation & Setup
clone the repository:

git clone [https://github.com/saamr6/local-ai-review-analyzer.git](https://github.com/saamr6/local-ai-review-analyzer.git)

cd local-ai-review-analyzer

Install the required dependencies:
```
pip install -r requirements.txt
```
Run the application:
```
streamlit run app.py
```
## Customization
To use a different local model (e.g., mistral, gemma2, or qwen2.5), update the model parameter inside app.py:

```
response = ollama.generate(
    model="llama3.2",
    prompt=f"{system_prompt}\n\nReview text: {review_text}",
)
```
## Tech Stack
Frontend: Streamlit

LLM Runtime: Ollama (llama3.2)

Data Handling: Pandas & OpenPyXL
