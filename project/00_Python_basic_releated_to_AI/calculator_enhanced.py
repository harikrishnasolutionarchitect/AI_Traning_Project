#!/usr/bin/env python3
"""Enhanced interactive calculator that:
- accepts two numbers (int/float, supports big ints)
- supports operations: +, -, *, /, %, ** (and word forms)
- prints result with formatting options
- saves to multiple formats (txt, csv, json, html)
- supports custom save locations
- includes email sharing capability
"""

import json
import os
import re
import smtplib
import sys
from datetime import datetime
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from pathlib import Path
from typing import Union, Dict, Tuple, Optional

Number = Union[int, float]
DOWNLOADS = Path(r"C:\Downloads")
DEFAULT_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <style>
        body { font-family: Arial, sans-serif; margin: 2em; }
        .result { font-size: 1.2em; color: #2c3e50; }
        .timestamp { color: #7f8c8d; }
    </style>
</head>
<body>
    <div class="result">{a} {op} {b} = {result}</div>
    <div class="timestamp">Calculated on: {timestamp}</div>
</body>
</html>
"""

def get_valid_operations() -> Dict[str, str]:
    """Returns mapping of operation symbols to their word forms."""
    return {
        "+": "add", "-": "subtract", "*": "multiply",
        "/": "divide", "%": "modulo", "**": "power"
    }

def parse_number(s: str) -> Number:
    """Parse string into int or float, with improved error messages."""
    s = s.strip()
    try:
        return int(s)
    except ValueError:
        try:
            return float(s)
        except ValueError:
            raise ValueError(
                f"Invalid number: {s!r}. Please enter a valid integer or decimal number."
            )

def get_operation() -> str:
    """Get and validate operation from user with helper text."""
    ops = get_valid_operations()
    op_list = f"Available operations:\n" + \
              "\n".join(f"  {k} or {v}" for k, v in ops.items())
    print(op_list)
    
    while True:
        op = input("\nOperation: ").strip().lower()
        if op in ops or op in ops.values():
            return op
        print(f"Invalid operation. {op_list}")

def calculate(a: Number, b: Number, op: str) -> Number:
    """Calculate result with comprehensive operation support."""
    ops = get_valid_operations()
    op = op.strip().lower()
    
    # Normalize operation (convert word form to symbol)
    op_symbol = next((k for k, v in ops.items() if v == op), op)
    
    if op_symbol == "+":
        return a + b
    if op_symbol == "-":
        return a - b
    if op_symbol == "*":
        return a * b
    if op_symbol == "/":
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero")
        return a / b
    if op_symbol == "%":
        if b == 0:
            raise ZeroDivisionError("Cannot calculate modulo with zero")
        return a % b
    if op_symbol == "**":
        return a ** b
    raise ValueError(f"Unsupported operation: {op!r}")

def get_safe_filename(base: str) -> str:
    """Convert string to safe filename."""
    return re.sub(r'[<>:"/\\|?*]', '_', base)

def save_result(a: Number, b: Number, op: str, result: Number, 
                format_type: str = "all", save_dir: Optional[Path] = None) -> Dict[str, Path]:
    """Save calculation result in specified format(s).
    
    Args:
        format_type: "txt", "csv", "json", "html", or "all"
        save_dir: Custom save directory (defaults to DOWNLOADS)
    
    Returns:
        Dict mapping format to saved file paths
    """
    save_dir = save_dir or DOWNLOADS
    save_dir.mkdir(parents=True, exist_ok=True)
    
    ts = datetime.now()
    base_name = f"calculation_{ts.strftime('%Y%m%d_%H%M%S')}"
    saved_files = {}
    
    data = {
        "timestamp": ts.isoformat(sep=" "),
        "a": a,
        "op": op,
        "b": b,
        "result": result
    }
    
    if format_type in ("txt", "all"):
        path = save_dir / f"{base_name}.txt"
        with path.open("w", encoding="utf-8") as f:
            f.write(f"{a} {op} {b} = {result}\n")
            f.write(f"Timestamp: {ts.isoformat(sep=' ')}\n")
        saved_files["txt"] = path
    
    if format_type in ("csv", "all"):
        path = save_dir / "calculation_history.csv"
        header_needed = not path.exists()
        with path.open("a", encoding="utf-8") as f:
            if header_needed:
                f.write("timestamp,a,op,b,result\n")
            f.write(f"{ts.isoformat(sep=' ')},{a},{op},{b},{result}\n")
        saved_files["csv"] = path
    
    if format_type in ("json", "all"):
        path = save_dir / f"{base_name}.json"
        with path.open("w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)
        saved_files["json"] = path
    
    if format_type in ("html", "all"):
        path = save_dir / f"{base_name}.html"
        html_content = DEFAULT_TEMPLATE.format(**data)
        with path.open("w", encoding="utf-8") as f:
            f.write(html_content)
        saved_files["html"] = path
    
    return saved_files

def send_email(files: Dict[str, Path], to_email: str) -> bool:
    """Send calculation results via email.
    
    Requires environment variables:
    - SMTP_SERVER: SMTP server address
    - SMTP_PORT: SMTP port (usually 587 for TLS)
    - SMTP_USER: SMTP username
    - SMTP_PASS: SMTP password
    """
    try:
        smtp_server = os.environ["SMTP_SERVER"]
        smtp_port = int(os.environ["SMTP_PORT"])
        smtp_user = os.environ["SMTP_USER"]
        smtp_pass = os.environ["SMTP_PASS"]
    except KeyError as e:
        print(f"Missing email configuration: {e}")
        return False
    
    msg = MIMEMultipart()
    msg["From"] = smtp_user
    msg["To"] = to_email
    msg["Subject"] = "Calculation Results"
    
    body = "Please find your calculation results attached.\n\n"
    body += "\n".join(f"- {fmt}: {path}" for fmt, path in files.items())
    msg.attach(MIMEText(body, "plain"))
    
    try:
        with smtplib.SMTP(smtp_server, smtp_port) as server:
            server.starttls()
            server.login(smtp_user, smtp_pass)
            server.send_message(msg)
        return True
    except Exception as e:
        print(f"Failed to send email: {e}")
        return False

def main() -> None:
    """Interactive calculator main loop."""
    print("Enhanced Calculator")
    print("==================")
    
    # Get input numbers
    while True:
        try:
            a = parse_number(input("\nFirst number: "))
            b = parse_number(input("Second number: "))
            break
        except ValueError as e:
            print(e)
    
    # Get operation
    op = get_operation()
    
    # Calculate
    try:
        result = calculate(a, b, op)
        print(f"\nResult: {a} {op} {b} = {result}")
    except Exception as e:
        print(f"Error: {e}")
        return
    
    # Save results
    save = input("\nSave results? (y/N): ").strip().lower() == "y"
    if save:
        # Get save options
        print("\nAvailable formats: txt, csv, json, html, all")
        fmt = input("Format (default: all): ").strip().lower() or "all"
        
        custom_dir = input("Custom save directory (empty for C:\\Downloads): ").strip()
        save_dir = Path(custom_dir) if custom_dir else DOWNLOADS
        
        try:
            saved = save_result(a, b, op, result, fmt, save_dir)
            print("\nSaved files:")
            for fmt, path in saved.items():
                print(f"- {fmt}: {path}")
        except Exception as e:
            print(f"Error saving results: {e}")
            return
        
        # Email option
        email = input("\nSend results via email? (y/N): ").strip().lower() == "y"
        if email:
            while True:
                to_email = input("Email address: ").strip()
                if "@" in to_email and "." in to_email:
                    break
                print("Invalid email address")
            
            if send_email(saved, to_email):
                print(f"Results sent to {to_email}")
            else:
                print("Failed to send email")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nOperation cancelled")
        sys.exit(0)