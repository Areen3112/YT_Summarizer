# 🎥 YouTube Video Summarizer

An AI-powered web application that summarizes YouTube videos using **Groq LLMs**, **LangChain**, and **Streamlit**. Instead of watching lengthy videos, users can quickly obtain concise, structured summaries by simply providing the video URL.

---

## 🚀 Features

* 📺 Summarize any YouTube video using its URL
* 🤖 Powered by Groq's fast Large Language Models
* 🦜 Built using LangChain for LLM orchestration
* 🎯 Simple and interactive Streamlit interface
* ⚡ Generates concise and readable summaries within seconds
* 🔑 Uses your own Groq API key for secure access

---

## 🛠️ Tech Stack

* Python
* Streamlit
* LangChain
* LangChain Groq
* Groq API
* YouTube Transcript API
* python-dotenv

---

## 📂 Project Structure

```text
.
├── app.py
├── .env            # Optional (for local development)
├── .gitignore
└── README.md
```

---

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/Areen3112YT_Summarizer.git
cd YT_Summarizer
```

Install dependencies:

```bash
pip install -r requirements.txt
```

or

```bash
pip install streamlit langchain langchain-groq youtube-transcript-api python-dotenv
```

---

## ▶️ Running the Application

Start the Streamlit application:

```bash
streamlit run app.py
```

The application will open in your browser.

---

## 📖 How to Use

1. Launch the application.
2. Enter your **Groq API Key**.
3. Paste the **YouTube Video URL**.
4. Click the **Summarize** button.
5. Wait a few seconds while the application:

   * Extracts the video transcript
   * Processes it using LangChain
   * Sends it to Groq's LLM
   * Displays a concise summary

---

## 💡 Use Cases

* Summarize educational lectures
* Understand technical tutorials quickly
* Review conference talks
* Extract key points from podcasts
* Save time on long-form video content

---

## 📸 Demo

You can add screenshots or a GIF of the application here.

---

## 🔮 Future Improvements

* Multiple summary styles (Detailed, Bullet Points, Notes)
* Multi-language support
* Download summary as PDF
* Copy-to-clipboard functionality
* Chat with the summarized video
* Timestamp-based summaries
* Keyword extraction
* Video insights and action items

---

## 🤝 Contributing

Contributions are welcome! Feel free to fork the repository, improve the project, and submit a pull request.

---

## 📄 License

This project is licensed under the MIT License.

---

## 👨‍💻 Author

**Areen Joshi**

AI Engineering Student | AI & Full-Stack Developer

If you found this project useful, consider giving it a ⭐ on GitHub!
