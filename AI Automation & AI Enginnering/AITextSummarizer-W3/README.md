WEEK 3 : 

AI Text Summarizer

A beginner-friendly AI-powered text summarization application built using Python and Google's Gemini API. It converts long text into short, easy-to-understand summaries.

FEATURES :
- Short Summary: Generates a summary in approximately 50 words.
- Detailed Summary: Generates a summary in approximately 150 words.
- Bullet Points: Summarizes text into 5 key points.
- Simple English: Uses easy-to-understand language.
- Input Validation: Handles empty text and invalid choices.
- Error Handling: Handles API errors.

TECH STACK :
- Python
- Google Gemini API
- google-genai
- python-dotenv

PROJECT STRUCTURE:
AITextSummarizer-W3/
│
├── main.py
├── .env
├── .gitignore
└── README.md

How It Works :
- The user enters the text to summarize.
- The application displays three summarization options.
- The selected option is converted into a prompt.
- The prompt is sent to Google's Gemini API.
- Gemini generates the summary and displays the result.

Install Dependencies:
pip install google-genai python-dotenv

Configure your API key :
.env file
GEMINI_API_KEY=your_actual_api_key

Run the application:
python main.py