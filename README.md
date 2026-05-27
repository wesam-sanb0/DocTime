# DocTime Sample

DocTime is a Python Tkinter desktop project for medical appointment booking demonstration. It provides a guided flow for entering patient details, checking basic symptoms, selecting a doctor and appointment date, choosing payment method, and confirming the booking.

This project was developed as a university group project.

## What DocTime Sample Does

- Patient form: collect full name, age, ID number, and phone number.
- Age verification: flags users under 18 to attend with a guardian.
- Symptom screening: takes Yes/No answers and gives a basic recommendation.
- Doctor selection: choose from morning and afternoon doctor shifts.
- Date selection: enter preferred appointment date.
- Payment flow: choose debit card or cash, with debit card details when selected.
- Confirmation: validates required fields and shows final appointment summary.

## Tech Stack

- Language: Python
- UI Framework: Tkinter and ttk
- Runtime: Python 3.x
- Packaging option: PyInstaller (optional, for .exe builds)

## Project Structure

Medical_ Appointment_project/
	CompProject.py
	README.md

## Quick Start

1. Install Python 3 if not already installed.
2. Open terminal in the project folder.
3. Run the application:

```powershell
py CompProject.py
```

If `py` is not available:

```powershell
python CompProject.py
```

## Main Flow in the App

- Personal Information section: enter patient details and verify age.
- Symptoms Screening section: answer symptom questions and analyze results.
- Doctor and Time section: choose doctor shift and appointment date.
- Payment section: select debit card or cash.
- Confirm Appointment button: complete booking and show confirmation dialog.


## Project Status

Current implementation includes:

- Professional desktop UI layout with responsive spacing and scrolling support.
- Complete booking form with validation and confirmation dialog.
- Symptom analysis recommendations based on user answers.
- Doctor/time and payment selection workflow.
