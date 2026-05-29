# HexSoftwares AI Chatbot

## Project Overview
AI-powered chatbot developed using Botpress, Python Flask, and NLP techniques to provide automated customer support and conversational interaction.

## Features
- Conversational chatbot interaction
- Intent-based response handling
- Customer support automation
- NLP tokenization and preprocessing
- API-based backend communication
- Botpress integration

## Technologies Used
- Python
- Flask
- Botpress
- NLTK
- ngrok

## System Workflow
User
↓
Botpress Chat Interface
↓
Flask Backend API
↓
NLP Processing
↓
Response Generation
↓
Botpress Displays Response

## Installation

### Clone Repository
git clone <repo-link>

### Install Dependencies
pip install -r requirements.txt

### Run Flask Server
python app.py

### Start ngrok
ngrok http 5000

## API Endpoint
POST /chat

Example Request:
{
  "message": "hello"
}

## Future Improvements
- Advanced NLP
- Database integration
- Voice support
- Multi-language support

## Screenshots
(Add screenshots here)