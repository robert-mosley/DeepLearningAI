# DeepLearningIO

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.111.1-green.svg)](https://fastapi.tiangolo.com/)
[![Node.js](https://img.shields.io/badge/Node.js-18+-green.svg)](https://nodejs.org/)

A full-stack web application for evaluating machine learning model predictions. Upload JSON data with predictions and labels, get accuracy metrics, and AI-powered failure analysis using Claude.

## Features

- **File Upload**: Upload JSON files containing prediction-label pairs
- **Accuracy Calculation**: Compute model accuracy and failure statistics
- **AI Analysis**: Get insights on model failures using Anthropic's Claude
- **Modern UI**: Clean, responsive frontend built with vanilla JavaScript
- **FastAPI Backend**: High-performance Python API with automatic validation

## Table of Contents

- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Environment Setup](#environment-setup)
- [Usage](#usage)
- [API Endpoints](#api-endpoints)
- [Project Structure](#project-structure)
- [Contributing](#contributing)
- [License](#license)

## Prerequisites

- Python 3.8+
- Node.js 18+
- Virtual environment (recommended)

## Installation

### Backend Setup

1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/DeepLearningIO.git
   cd DeepLearningIO
   ```

2. Create and activate virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### Frontend Setup

1. Navigate to frontend directory:
   ```bash
   cd frontend
   ```

2. Install Node.js dependencies:
   ```bash
   npm install
   ```

## Environment Setup

Create a `.env` file in the root directory and add your Anthropic API key:

```bash
ANTHROPIC_API_KEY=your_anthropic_api_key_here
```

## Usage

1. **Start the Backend**:
   ```bash
   ./venv/bin/python -m uvicorn app:app --reload --host 0.0.0.0 --port 8000
   ```

2. **Start the Frontend** (in a new terminal):
   ```bash
   cd frontend
   npm start
   ```

3. Open your browser and go to `http://localhost:3000`

4. Upload a JSON file with the following format:
   ```json
   [
     {"prediction": "cat", "label": "cat"},
     {"prediction": "dog", "label": "cat"},
     {"prediction": "bird", "label": "bird"}
   ]
   ```

5. View the accuracy results and AI-generated failure analysis.

## API Endpoints

### GET /
Health check endpoint.

**Response:**
```json
{
  "message": "DeepLearningIO FastAPI backend is running"
}
```

### POST /evaluate
Upload and evaluate a JSON file.

**Request:**
- `data_file`: JSON file containing an array of objects with `prediction` and `label` keys

**Response:**
```json
{
  "results": {
    "accuracy": 0.67,
    "failures": [
      {"prediction": "dog", "label": "cat"}
    ]
  }
}
```

## Project Structure

```
DeepLearningIO/
├── app.py                 # FastAPI backend
├── analyze.py             # Claude-powered failure analysis
├── eval.py                # Evaluation logic
├── train.py               # Training utilities
├── requirements.txt       # Python dependencies
├── README.md              # This file
├── frontend/
│   ├── package.json       # Node.js dependencies
│   ├── server.js          # Express server
│   └── public/
│       ├── index.html     # Frontend UI
│       └── script.js      # Frontend logic
└── venv/                  # Virtual environment (not committed)
```

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
