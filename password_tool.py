import secrets
import string
import argparse
from zxcvbn import zxcvbn
from rich.console import Console
from rich.panel import Panel
from rich.text import Text
from rich.prompt import Prompt

console = Console()

def check_strength(password):
    """
    Evaluates the strength of a password using zxcvbn.
    Returns the score (0-4) and feedback.
    """
    result = zxcvbn(password)
    score = result['score']
    feedback = result['feedback']
    return score, feedback

def generate_password(length=12, use_symbols=True, use_numbers=True):
    """
    Generates a secure random password.
    """
    if length < 8:
        console.print("[yellow]Warning: Password length checks typically recommend at least 8 characters.[/yellow]")
    
    alphabet = string.ascii_letters
    if use_numbers:
        alphabet += string.digits
    if use_symbols:
        alphabet += string.punctuation

    while True:
        password = ''.join(secrets.choice(alphabet) for _ in range(length))
        # Ensure it meets criteria
        if (any(c.islower() for c in password)
                and any(c.isupper() for c in password)
                and (not use_numbers or any(c.isdigit() for c in password))
                and (not use_symbols or any(c in string.punctuation for c in password))):
            return password

def display_results(password, score, feedback):
    """
    Displays the results using rich formatting.
    """
    score_colors = {
        0: "red",
        1: "orange1",
        2: "yellow",
        3: "green",
        4: "bright_green"
    }
    
    score_text = {
        0: "Very Weak",
        1: "Weak",
        2: "Fair",
        3: "Good",
        4: "Strong"
    }

    color = score_colors.get(score, "white")
    rating = score_text.get(score, "Unknown")
    
    message = Text()
    message.append(f"Password: {password}\n", style="bold")
    message.append(f"Strength Score: {score}/4 ({rating})\n", style=color)
    
    if feedback.get('warning'):
        message.append(f"\nWarning: {feedback['warning']}\n", style="bold red")
    
    if feedback.get('suggestions'):
        message.append("\nSuggestions:\n", style="bold blue")
        for suggestion in feedback['suggestions']:
            message.append(f"- {suggestion}\n", style="blue")
            
    panel = Panel(message, title="Password Analysis", border_style=color)
    console.print(panel)

def main():
    parser = argparse.ArgumentParser(description="Password Strength Checker and Generator")
    parser.add_argument("-c", "--check", help="Check the strength of a password", type=str)
    parser.add_argument("-g", "--generate", help="Generate a password", action="store_true")
    parser.add_argument("-l", "--length", help="Length of the generated password (default: 12)", type=int, default=12)
    parser.add_argument("-ns", "--no-symbols", help="Exclude symbols from generated password", action="store_true")
    parser.add_argument("-nn", "--no-numbers", help="Exclude numbers from generated password", action="store_true")
    
    args = parser.parse_args()

    if args.check:
        score, feedback = check_strength(args.check)
        display_results(args.check, score, feedback)
    
    elif args.generate:
        password = generate_password(
            length=args.length,
            use_symbols=not args.no_symbols,
            use_numbers=not args.no_numbers
        )
        score, feedback = check_strength(password)
        # console.print(f"[bold]Generated Password:[/bold] {password}")
        display_results(password, score, feedback)
        
    else:
        # Interactive mode if no args provided
        console.print("[bold cyan]Welcome to the Password Tool![/bold cyan]")
        choice = Prompt.ask("Choose an option", choices=["check", "generate", "exit"], default="check")
        
        if choice == "check":
            pwd = Prompt.ask("Enter password to check")
            score, feedback = check_strength(pwd)
            display_results(pwd, score, feedback)
        elif choice == "generate":
            length = int(Prompt.ask("Enter length", default="12"))
            password = generate_password(length=length)
            score, feedback = check_strength(password)
            display_results(password, score, feedback)
        else:
            console.print("Goodbye!")

if __name__ == "__main__":
    main()
