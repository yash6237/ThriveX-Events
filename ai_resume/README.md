# AI Resume Builder

This is a simple AI-powered resume builder website built with Flask and Vanilla JavaScript.

## Project Structure
- `app.py`: The Flask backend that handles requests.
- `templates/`: HTML templates for the website.
- `static/`: Static files like CSS and JS.
- `uploads/`: Directory for any uploaded resumes or files.

## How to Run
1. Navigate to the project directory:
   ```bash
   cd ai_resume
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the application:
   ```bash
   python app.py
   ```
4. Open your browser and go to `http://127.0.0.1:5000`

## Features
- Modern UI using Bootstrap 5.
- Simple form to collect user details and experience.
- AI Simulation: Currently mocks the AI generation process. You can integrate OpenAI or Claude API in `app.py` to make it fully functional.
