# Voice Agent

A simple production-ready Python voice assistant that listens to your microphone, sends your speech to Gemini, and speaks the response aloud.

## Requirements

- Python 3.12
- A Gemini API key
- A working microphone

## Installation

Clone or open this project folder:

```bash
cd voice-agent
```

## Virtual Environment Setup

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

Activate it on macOS or Linux:

```bash
source venv/bin/activate
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

If `PyAudio` fails to install, install the system audio dependencies for your operating system and run the command again.

## Add Your Gemini API Key

Create a `.env` file from the example:

```bash
copy .env.example .env
```

On macOS or Linux:

```bash
cp .env.example .env
```

Open `.env` and add your key:

```env
GEMINI_API_KEY=your_api_key_here
```

## Run

```bash
python main.py
```

The assistant will keep listening until you say:

- `exit`
- `quit`
- `stop`
