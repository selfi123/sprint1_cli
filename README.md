# Trainee Gradebook CLI

A command-line application for loading, validating, grading, and persisting trainee records.

## Setup

```bash
pip install -r requirements.txt
```

## Usage

```bash
python cli.py load trainees.txt

# Add a single record
python cli.py add Alice 88

# List all records or only passing ones
python cli.py list
python cli.py list --passing

# Show summary statistics 
python cli.py report

# Fetch supplementary trainee info from public API
python cli.py fetch 3

# Save or restore gradebook state as JSON
python cli.py save backup.json
python cli.py load-state backup.json
```

## Quality Checks

```bash
mypy gradebook/ cli.py
pytest -v --cov=gradebook --cov-report=term-missing
```