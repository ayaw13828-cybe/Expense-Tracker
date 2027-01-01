# Smart Expense Tracker

## Project Description

An AI-powered expense tracking application
built using Streamlit and Gemini AI.

Technicians can submit expenses through
Arabic or English messages or receipt images.

The AI extracts expense information and
stores valid records in an SQLite database.

## Features

- Text expense extraction.
- Receipt image processing.
- Multiple expenses extraction.
- Amount validation.
- Clarification for unclear amounts.
- SQLite database.
- Expense dashboard.
- CSV export.
- Error handling and retries.

## Technologies

- Python
- Streamlit
- Gemini AI
- SQLite
- Pandas

## Installation

Install the required packages:

pip install -r requirements.txt

## API Configuration

Create a .env file:

GEMINI_API_KEY=your_api_key

## Run

streamlit run app.py