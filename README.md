# 🏛️ JusticeAI Pakistan - AI Legal Assistant

A comprehensive AI-powered legal analysis application specifically designed for Pakistani law, providing bilingual support (English/Urdu) and detailed legal guidance.

![JusticeAI Pakistan](https://img.shields.io/badge/JusticeAI-Pakistan-green)
![Python](https://img.shields.io/badge/Python-3.11+-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red)
![LangChain](https://img.shields.io/badge/LangChain-0.1+-orange)

## 🌟 Features and Demo

- **🤖 AI-Powered Analysis**: Uses Google Gemini AI for comprehensive legal analysis                            <img width="1918" height="848" alt="image" src="https://github.com/user-attachments/assets/edf4baaa-1d9f-42d6-9aec-a01297621cde" />

- **🇵🇰 Pakistani Law Database**: Extensive database of Pakistani laws and regulations
- **🌐 Bilingual Support**: Full English and Urdu interface
- **📋 Action Plans**: Step-by-step legal guidance and procedures
- **🎨 Professional UI**: Beautiful, responsive interface with Pakistani legal theme
- **⚖️ Comprehensive Coverage**: Covers criminal, civil, family, property, and business law

## 🚀 Quick Start

### Prerequisites

- Python 3.11 or higher
- Google Gemini API key

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/justiceai-pakistan.git
   cd justiceai-pakistan
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**
   ```bash
   cp .env.example .env
   ```
   Edit `.env` and add your Google Gemini API key:
   ```
   GEMINI_API_KEY=your_api_key_here
   ```

4. **Run the application**
   ```bash
   python run_app.py
   ```
   Or manually:
   ```bash
   streamlit run fro.py
   ```

5. **Open your browser**
   Navigate to `http://localhost:8501`

## 📁 Project Structure

```
justiceai-pakistan/
├── fro.py                 # Frontend Streamlit application
├── back.py                # Backend AI logic and legal database
├── run_app.py             # Application launcher script
├── requirements.txt       # Python dependencies
├── .env.example          # Environment variables template
├── .gitignore            # Git ignore file
└── README.md             # This file
```

## 🔧 Configuration

### Environment Variables

Create a `.env` file in the root directory:

```env
GEMINI_API_KEY=your_google_gemini_api_key_here
```

### Getting Google Gemini API Key

1. Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Create a new API key
3. Copy the key and add it to your `.env` file

## 🎯 Usage

1. **Enter Legal Query**: Describe your legal situation in detail
2. **Select Language**: Choose between English or Urdu
3. **Analyze**: Click "⚙️ Analyze Case & Get Action Plan"
4. **Review Results**: Get comprehensive legal analysis with:
   - Legal analysis of your situation
   - Your rights and protections
   - Step-by-step action plan
   - Required documents and procedures

## 📚 Legal Coverage

The application covers:

- **Criminal Law**: Pakistan Penal Code sections
- **Constitutional Rights**: Fundamental rights and protections
- **Civil Law**: Property, contracts, and civil procedures
- **Family Law**: Marriage, divorce, inheritance
- **Business Law**: Corporate, tax, and commercial law
- **Labor Law**: Employment rights and regulations
- **Consumer Protection**: Consumer rights and remedies

## 🛠️ Development

### Running in Development Mode

```bash
# Install development dependencies
pip install -r requirements.txt

# Run with auto-reload
streamlit run fro.py --server.runOnSave true
```

### Project Architecture

- **Frontend**: Streamlit with custom CSS styling
- **Backend**: LangChain with Google Gemini integration
- **Legal Database**: Comprehensive Pakistani law knowledge base
- **AI Agent**: Intelligent legal analysis and guidance system

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## ⚠️ Disclaimer

**Important Legal Notice**: JusticeAI Pakistan provides legal information based on Pakistani laws. This is not legal advice. Always consult with a qualified lawyer for your specific situation.

**نوٹس**: جسٹس اے آئی صرف حقوقی معلومات فراہم کرتا ہے، قانونی مشورہ نہیں۔ اپنے کیس کے لئے ہمیشہ تجربہ کار وکیل سے رجوع کریں۔

## 📞 Support

- **Issues**: [GitHub Issues](https://github.com/yourusername/justiceai-pakistan/issues)
- **Discussions**: [GitHub Discussions](https://github.com/yourusername/justiceai-pakistan/discussions)

## 🙏 Acknowledgments

- Google Gemini AI for powerful language processing
- LangChain for AI agent framework
- Streamlit for the web interface
- Pakistani legal community for law database

---

**Made with ❤️ for the Pakistani legal community**
