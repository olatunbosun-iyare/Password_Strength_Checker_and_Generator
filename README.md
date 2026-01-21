# Password Strength Checker and Generator

A Python-based CLI tool to evaluate the strength of passwords and generate secure ones. This tool uses `zxcvbn` for realistic strength estimation and `secrets` to generate cryptographically strong random passwords.

## Features

- **Password Strength Checker**:
  - Scores passwords from 0 (very weak) to 4 (strong).
  - Provides feedback on *why* a password is weak.
  - Gives suggestions for improvement.
- **Password Generator**:
  - Generates passwords of customizable length.
  - Option to include/exclude numbers and symbols.
  - Ensures at least one character from each selected category is included.
- **Rich Interface**: Uses the `rich` library for colored, formatted terminal output.

## Installation

1.  **Clone the repository** (or download usage files):
    ```bash
    git clone <repository-url>
    cd Password_Strength_checker_and_Generator
    ```

2.  **Install dependencies**:
    It is recommended to use a virtual environment.
    ```bash
    python3 -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    pip install -r requirements.txt
    ```

## Usage

You can run the script in interactive mode or using command-line arguments.

### Interactive Mode

Simply run the script without arguments:

```bash
python3 password_tool.py
```

### Command Line Arguments

#### Check a Password
```bash
python3 password_tool.py --check "mypassword123"
```

**Output Example:**
![Strength Check Example](https://via.placeholder.com/600x200?text=Strength+Check+Output+Simulation)
(Textual representation):
```text
Password: mypassword123
Strength Score: 0/4 (Very Weak)

Warning: This is a top-10 common password.
Suggestions:
- Add another word or two. Uncommon words are better.
```

#### Generate a Password
Generate a random secure password (default length 12):
```bash
python3 password_tool.py --generate
```

Specify length and options:
```bash
python3 password_tool.py --generate --length 20 --no-symbols
```

## Security Note

This tool is checked against `zxcvbn`, which is a realistic password strength estimator. It detects names, dates, and common patterns. However, always ensure your environment is secure when handling real passwords.

## Requirements

- Python 3.x
- `rich`
- `zxcvbn`
