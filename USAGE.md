# DIVYASTRA - Quick Usage Guide

## 🚀 Getting Started (3 Steps)

### 1. Install Dependencies
```bash
pip install httpx openai
```

### 2. Run Basic Scan
```bash
python simple_divyastra.py
```

### 3. Run Advanced Zero-Day Hunter
```bash
python simple_zero_day_hunter.py
```

## 📋 What Each Tool Does

### `simple_divyastra.py`
- ✅ Basic web reconnaissance
- ✅ Port scanning
- ✅ Vulnerability detection
- ✅ Security headers check
- ✅ JSON reports

### `simple_zero_day_hunter.py`
- 🤖 AI-powered analysis
- 🔍 JavaScript vulnerability scanning
- 🎯 API endpoint testing
- 🧠 Zero-day candidate identification
- 📊 Advanced scoring system

## 🔧 Optional: Set OpenAI Key for AI Features
```bash
# Windows
set OPENAI_API_KEY=your_key_here

# Linux/Mac
export OPENAI_API_KEY=your_key_here
```

## 📁 Clean Project Structure
```
divyastra-main/
├── simple_divyastra.py          # Main basic scanner
├── simple_zero_day_hunter.py    # Advanced AI hunter
├── requirements.txt             # Minimal dependencies
├── cleanup.py                   # Project cleanup script
├── USAGE.md                     # This file
└── reports/                     # Generated reports
```

## 🛠️ Project Cleanup
Run this to remove unnecessary files:
```bash
python cleanup.py
```

## 📊 Example Output

### Basic Scanner
```
🚀 DIVYASTRA - AI-Powered Web Penetration Testing
✅ Target added: example.com
📡 Web reconnaissance...
  ✅ Found 2 open ports
🔍 Vulnerability scanning...
  ✅ Found 3 potential issues
📋 Summary for example.com:
  • Open ports: 2
  • Vulnerabilities: 3
```

### Zero-Day Hunter
```
🎯 Starting zero-day hunting on example.com
🔍 Analyzing JavaScript files...
🔍 Analyzing API endpoints...
🤖 Running AI-enhanced analysis...
🎯 Identifying zero-day candidates...

📊 Zero-Day Hunting Results for example.com
JS Vulnerabilities: 2
API Issues: 1
Zero-Day Candidates: 1
  • XSS Vulnerability (Score: 85)
```

## ⚠️ Important Notes

- **Only test targets you own or have permission to test**
- Both tools are non-destructive and safe
- Reports are saved to JSON files
- AI features require OpenAI API key (optional)

## 🔍 Troubleshooting

**Missing Dependencies:**
```bash
pip install httpx openai requests beautifulsoup4
```

**Permission Issues:**
```bash
mkdir reports
chmod 755 reports
```

**Clean Start:**
```bash
python cleanup.py
python simple_divyastra.py
```

---

**Ready to hunt for vulnerabilities responsibly! 🎯🛡️**