# OzAI — Voice-Based Conversational AI Assistant

Ozai is a modular, terminal-based **voice assistant** that enables natural, multi-turn spoken conversations with an AI persona inspired by **Fire Lord Ozai** from *Avatar: The Last Airbender*.  
The system integrates **speech recognition, conversational reasoning, memory management, and speech synthesis** in a clean, extensible architecture designed to scale from local usage to web or cloud deployment.

---

## Features

- **Speech-to-Text (STT)** using OpenAI Whisper
- **Multi-turn conversational AI** with memory and context trimming
- **Text-to-Speech (TTS)** using OpenAI’s cloud TTS models
- **Character-driven persona** via system-level prompt engineering
- **Modular architecture** with clear separation of concerns
- **Hands-free conversational loop** (speak → respond → speak)

---

## Installation

### Clone the Repository
```bash
git clone https://github.com/furk77/OzAI.git
cd ozai
```
### Create Virtual Environment (Recommended)
```bash
python3 -m venv venv
source venv/bin/activate
```
### Install Dependencies
```bash
pip install -r requirements.txt
```
### Add your OpenAI API key
Add your api key to the first line in the secrets.env file that says:
```bash
API_KEY=
```
## Usage
Run OzAI:
```bash
python main.py
```
