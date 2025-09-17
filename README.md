# AIToExcel  

> 🧠 Turn requests into **Excel formulas** directly inside your spreadsheets — powered by GPT.  

---

## ✨ Overview  

**AIToExcel** is a smart assistant that works directly inside Microsoft Excel.  
It allows users to type a natural language request (e.g.  

```
!!!calculate sum from A1:A100
```  

) and automatically transforms it into a valid **Excel formula**.  

- ✅ If the request is valid → AIToExcel replaces the cell with the correct formula.  
- ❌ If the request is not related to Excel formulas → it writes back:  
  ```
  Invalid request error
  ```  

---

## ⚙️ How It Works  

1. **Mark a cell** with a trigger (`!!!`) and type your request.  
2. AIToExcel checks the **active cell** every few seconds.  
3. The request is sent to **ChatGPT (gpt-4.1-mini)**.  
4. - If successful → the cell is replaced with the formula.  
   - If invalid → the cell flashes **red** for a short time, then reverts back to your request (without the `!!!`).  
5. In debug mode, cells temporarily show `"Thinking..."` in yellow before the final result.  

---

## 🧩 Features  

- Works with **multiple Excel files** (as long as they are editable and on your machine).  
- Supports multiple sheets → always processes the **active cell**.  
- Fully customizable via `src/config.py`.  
- Error highlighting (red cell background).  
- Debug mode with `"Thinking..."` status.  
- Uses **.env** for your OpenAI API key.  

---

## Recommended GPT models for generating Excel formulas:

- gpt-5-mini: $0.25/input, $2.00/output per 1M tokens – fast, cheap, good for text tasks
- gpt-4.1-mini: $0.40/input, $1.60/output per 1M tokens – slightly more expensive, handles instructions well
- gpt-5: $1.25/input, $10.00/output per 1M tokens – expensive, overkill for simple formula generation
- gpt-4.1: $2.00/input, $8.00/output per 1M tokens – expensive, better to use mini

---

## 🔧 Configuration  

Main settings can be changed in:  

```python
# src/config.py

DEBUG_LVL = logging.INFO       # Logging level
ERROR_FLAG = True              # Show errors in Excel cells (red background)
GPT_TRIGGER = "!!!"            # Symbol that marks a cell for processing
POLL_INTERVAL = 3              # Interval (s) to check the active cell
POLL_INTERVAL_ERROR = 3        # Interval (s) after an error
AUTO_SAVE = False              # Auto-save workbook after changes
OPENAI_API_KEY = os.getenv("GPT_KEY")  # API key from .env
GPT_MODEL = "gpt-4.1-mini"     # GPT model to use
```

---

## 🚀 Installation  

Clone the repo and set up the environment:  

```bash
# Clone the repository
git clone https://github.com/yourusername/AIToExcel.git
cd AIToExcel

# Create and activate virtual environment
python -m venv venv
venv\Scripts\activate   # On Windows
# source venv/bin/activate   # On macOS/Linux

# Install dependencies
pip install -r requirements.txt

# Run the application
python run.py
```

Create a `.env` file in the project root:  

```
GPT_KEY=your_openai_api_key_here
```

---

## ▶️ Usage  

1. Open your Excel file.  
2. Select any editable cell.  
3. Type your request starting with `!!!`, for example:  

```
!!!average values from B2 to B20
```

4. AIToExcel will process the request and replace it with the formula:  

```
=AVERAGE(B2:B20)
```

5. If the request is invalid, the cell will show:  

```
Invalid request error
```

---

## 📸 Demo (example screenshots)  

- A cell marked with `!!!sum A1:A10` → replaced with `=SUM(A1:A10)`.  
- Invalid request (e.g. `!!!draw a cat`) → cell flashes red → restored to `draw a cat`.  
- Debug mode → `"Thinking..."` in yellow cell before final result.  

*(Screenshots/GIFs can be added here)*  

---

## 🔑 Requirements  

- Python 3.9+  
- Microsoft Excel (desktop version, with editing enabled)  
- OpenAI API key (`GPT_KEY` in `.env`)  

---

## 📜 License  

This project is licensed under the **MIT License**.  
You are free to use, modify, and distribute the software for any purpose,  
provided you include the original copyright notice.  

---

⚡ With AIToExcel, you’ll never waste time remembering Excel formulas again — just **describe it in English** and let GPT do the rest!
