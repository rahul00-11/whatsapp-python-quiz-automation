# WhatsApp Python Quiz Automation

Automate sending **daily Python quiz questions** to your WhatsApp using Python.  
This project sends **day-wise quizzes** with code snippets and multiple choice options.

---

## Features

- Sends **Python quizzes** automatically on WhatsApp Web
- Supports **day-wise quizzes** (Day 186, 187, …)
- Sends **code + options** without revealing answers
- Keeps track of **last sent quiz** in `sent_index.txt`
- Fully **automated once scheduled**

---

## Requirements

- Python 3.x
- Libraries:
  - `pandas`
  - `pywhatkit`
  - `schedule` (optional, for daily scheduling)
- WhatsApp Web logged in
- Internet connection

Install dependencies:
```bash
pip install pandas pywhatkit schedule
