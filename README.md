# MediScan 💊

[Link](https://jg42qyszihzqmrnaqjkyrm.streamlit.app/)

[![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=Streamlit&logoColor=white)](https://streamlit.io/)
[![Python](https://img.shields.io/badge/Python-3.8+-blue?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)

MediScan is an accessibility-first mobile web app that instantly translates confusing medical prescription labels into simple, easy-to-understand English.

## 🌟 Inspiration
Health literacy is a massive, universally understood problem. Millions of people—especially the elderly and non-native speakers—struggle to decode confusing medical jargon on prescription labels. Phrases like "Take 1 tab PO QD PRN" can easily lead to accidental overdoses or improper usage. We built MediScan to bridge this gap, ensuring complex medical instructions are clear, actionable, and safe.

## 🚀 Key Features
*   **Instant OCR:** Automatically extract text from prescription images using `easyocr`.
*   **AI-Powered Simplification:** Leverages LLM technology (Gemini) to translate dense medical jargon into 5th-grade reading level instructions.
*   **Accessibility-First:** Designed with high contrast, large fonts, and a user-friendly UI to be usable by everyone.
*   **Safe & Factual:** Engineered prompts ensure the output remains strictly factual and avoids hallucinated medical advice.

## 🛠️ Tech Stack
*   **Frontend:** [Streamlit](https://streamlit.io/)
*   **OCR:** [EasyOCR](https://github.com/JaidedAI/EasyOCR)
*   **AI:** Google Gemini API
*   **Language:** Python

## 📦 Setup & Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/yourusername/mediscan.git
    cd mediscan
    ```

2.  **Install dependencies:**
    Create a `requirements.txt` file (if not already present) with the following content:
    ```text
    streamlit
    easyocr
    google-genai
    opencv-python-headless
    ```
    Then run:
    ```bash
    pip install -r requirements.txt
    ```

3.  **Set up API Keys:**
    MediScan requires a Google Gemini API Key.
    Create a `.streamlit/secrets.toml` file in the project root:
    ```toml
    GEMINI_API_KEY = "your_actual_gemini_api_key_here"
    ```

4.  **Run the application:**
    ```bash
    streamlit run streamlit_app.py
    ```

## 🔮 Future Roadmap
*   **Multi-language Support:** Expanding translation to Spanish, Mandarin, and other languages.
*   **Text-to-Speech:** Adding audio playback for visually impaired users.
*   **Pharmacy Integration:** Direct integration with pharmacy systems to pull digital labels automatically.

## 🤝 Contributing
Contributions are welcome! Please feel free to submit a Pull Request.

---
*Built during a hackathon to solve real-world problems through accessible technology.*

