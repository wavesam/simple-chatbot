# AI Chat Bot with Streaming
A real-time streaming chat application powered by DeepSeek's AI model through the OpenRouter API. Features live text streaming that mimics ChatGPT's typing effect.

## 🚀 Features
Real-time Streaming: Text appears gradually as it's generated

Secure Configuration: API keys managed via environment variables

Simple Interface: Clean command-line interface

Exit Control: Type 'exit' to end the conversation

No Emojis: Configured for clean text responses

## 📋 Prerequisites
Python 3.7+

OpenRouter API account

API key from OpenRouter

## ⚡ Quick Start
### Clone the repository
```bash
git clone <your-repo-url>
cd ai-chat-bot
```
### Install dependencies
```bash
pip install requests python-dotenv
Configure environment variables
```
### Create .env file
```bash
echo "OPENROUTER_API_KEY=your_api_key_here" > .env
```
### Run the chat bot
```bash
python main.py
```
## 🔧 Configuration
### Environment Variables
Create a .env file in the root directory:
```
OPENROUTER_API_KEY=your_openrouter_api_key_here
```
### Model Configuration
The bot uses DeepSeek's chat model by default. You can modify the model in the code:

python
"model": "deepseek/deepseek-chat-v3.1"  # Change to any OpenRouter supported model
## 🎯 Usage
Start the program

Type your message and press Enter

Watch the AI response stream in real-time

Type 'exit' to quit the conversation

### Example:

```
You: Hello there!
Bot: Hello! How can I assist you today?
You: exit
```

## 📁 Project Structure
```
.
├── chat_bot.py          # Main application code
├── .env                 # Environment variables (ignored by git)
├── .gitignore          # Git ignore rules
└── README.md           # This file
```
## 🔒 Security Notes
API keys are stored in .env (included in .gitignore)

Never commit sensitive information to version control

Consider using environment variables in production

## 🛠️ Dependencies
requests - HTTP requests for API communication

python-dotenv - Environment variable management

### Install all dependencies:

```bash
pip install -r requirements.txt
```
