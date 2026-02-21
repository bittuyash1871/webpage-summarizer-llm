# Webpage Summarizer using Local LLM (Ollama)

## Overview

This project downloads a webpage, extracts its main readable content, and generates a concise summary using a locally running Large Language Model (LLM) via Ollama.

It demonstrates a simple end-to-end AI pipeline: data ingestion → cleaning → AI processing → output.

The entire system runs locally, meaning no paid APIs are required.

---

## What Problem Does This Solve?

Webpages often contain large amounts of text, navigation menus, ads, and scripts. Reading everything manually can be time-consuming.

This tool automatically:

* Fetches webpage content
* Removes irrelevant elements
* Extracts readable text
* Generates a summary

---

## Key Concepts Explained (Beginner Friendly)

### What is a Large Language Model (LLM)?

An LLM is an AI model trained to understand and generate human language. It can read text and produce summaries, explanations, or answers.

### What is Ollama?

Ollama is a tool that allows you to run AI models locally on your computer instead of calling cloud services.

This means:

* No API costs
* Better privacy
* Offline capability

### What is Web Scraping?

Web scraping means downloading a webpage’s HTML and extracting useful information from it.

### What is BeautifulSoup?

BeautifulSoup is a Python library that parses HTML and helps extract readable text while ignoring unnecessary elements like scripts or styling.

---

## How It Works (Technical Flow)

1. The script sends a request to download the webpage.
2. BeautifulSoup parses the HTML structure.
3. Irrelevant elements (scripts, styles, images) are removed.
4. Clean text is extracted.
5. A prompt is constructed for the LLM.
6. Ollama runs the local model to generate a summary.
7. The summary is printed in the terminal.

---

## Architecture

```
Webpage URL
    ↓
HTTP Request (requests library)
    ↓
HTML Parsing (BeautifulSoup)
    ↓
Text Cleaning
    ↓
Prompt Creation
    ↓
Local LLM via Ollama
    ↓
Generated Summary
```

---

## Features

* Runs fully locally
* No external API required
* Simple and lightweight pipeline
* Demonstrates real AI workflow
* Easy to extend

---

## Installation

### 1. Clone repository

```
git clone https://github.com/bittuyash1871/webpage-summarizer-llm.git
cd webpage-summarizer-llm
```

### 2. Install dependencies

```
pip install -r requirements.txt
```

### 3. Install Ollama

Download from:
https://ollama.com

Then pull a model:

```
ollama run llama3.2
```

---

## Usage

Run the script:

```
python summarize.py
```

The script will fetch the webpage and print a summary.

---

## Example Use Cases

* Summarizing blog posts
* Reviewing technical articles
* Quickly understanding documentation
* Research assistance

---

## Tech Stack

* Python
* Requests
* BeautifulSoup
* Ollama
* Local LLM (Llama model)

---

## Learning Goals

This project demonstrates:

* Basic web scraping
* Prompt construction
* Local AI inference
* Data preprocessing
* Script structuring

---

## Future Improvements

* Add command line input for URLs
* Support multiple models
* Save summaries to file
* Build a simple web interface
* Add chunking for long pages
* Integrate with RAG pipelines

---

## Author

Yash — exploring practical AI engineering and local LLM workflows.
