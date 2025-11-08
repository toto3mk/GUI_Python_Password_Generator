import random
import string
import math
import ttkbootstrap as tb
from ttkbootstrap.constants import *


# Password Generator


# This Function Take Paramiters from the GUI and Generate Password Accordingly
# Default length is 16, but can be changed in the GUI
def generate_aeonic_key(length=16, upper=True, lower=True, digits=True, symbols=True):
    charset = ""
    if upper:
        charset += string.ascii_uppercase  # a -> z ; 26 letters
    if lower:
        charset += string.ascii_lowercase  # A -> Z ; 26 letters
    if digits:
        charset += string.digits  # 0 -> 9 ; 10 digits
    if symbols:
        charset += "!@#$%^&*()-_+=[]{}|;:,.<>?~/\\\"'`"  # 32 symbols
        # You can add more symbols if needed
        # 94 printable ASCII symbols

    if not charset:
        return " No character sets selected"
    # Generate password by choosing random characters from the charset
    # choosing a random chracter at each index of the password

    return "".join(random.SystemRandom().choice(charset) for _ in range(length))


# Strength Analyzer
def analyze_key_strength(password: str):
    length = len(password)
    charset_size = 0
    symbol_set = "!@#$%^&*()-_+=[]{}|;:,.<>?~/\\\"'`"

    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_symbol = any(c in symbol_set for c in password)
    # returns True if any specific character type is present in the password

    if has_upper:
        charset_size += 26
    if has_lower:
        charset_size += 26
    if has_digit:
        charset_size += 10
    if has_symbol:
        charset_size += len(symbol_set)

    if charset_size == 0:
        return {"entropy": 0, "rating": "VOID"}
    # length: Number of characters in password
    # charset_size: Number of possible characters at each position
    # math.log2(charset_size): How many bits each character represents
    entropy_bits = length * math.log2(charset_size)

    if entropy_bits >= 128:
        rating = "UNBREAKABLE"
    elif entropy_bits >= 96:
        rating = "EXTREMELY STRONG"
    elif entropy_bits >= 80:
        rating = "VERY STRONG"
    elif entropy_bits >= 64:
        rating = "MODERATE"
    else:
        rating = "WEAK"

    return {"entropy": round(entropy_bits, 2), "rating": rating}


#  GUI
def generate_and_display():
    try:
        length = int(length_var.get())
    except ValueError:
        output_box.config(state="normal")
        output_box.delete(0, "end")
        output_box.insert(0, "Invalid length!")
        output_box.config(state="readonly")
        return

    password = generate_aeonic_key(
        length=length,
        upper=upper_var.get(),
        lower=lower_var.get(),
        digits=digits_var.get(),
        symbols=symbols_var.get(),
    )

    analysis = analyze_key_strength(password)

    output_box.config(state="normal")
    output_box.delete(0, "end")
    output_box.insert(0, password)
    output_box.config(state="readonly")

    entropy_label.config(text=f"Entropy: {analysis['entropy']} bits")
    strength_label.config(text=f"Strength: {analysis['rating']}")


# THEME + WINDOW
app = tb.Window(themename="darkly")
app.title("Passmeter")
app.geometry("600x400")

# Widgets
frame = tb.Frame(app, padding=20)
frame.pack(fill=BOTH, expand=YES)

tb.Label(frame, text="Strong Password Generator", font=("Segoe UI", 20, "bold")).pack(
    pady=10
)

length_var = tb.StringVar(value="24")
upper_var = tb.BooleanVar(value=True)
lower_var = tb.BooleanVar(value=True)
digits_var = tb.BooleanVar(value=True)
symbols_var = tb.BooleanVar(value=True)

controls = tb.Frame(frame)
controls.pack(pady=10)

tb.Label(controls, text="Length:").grid(row=0, column=0, padx=5)
tb.Entry(controls, textvariable=length_var, width=6).grid(row=0, column=1, padx=5)
tb.Checkbutton(controls, text="Uppercase", variable=upper_var).grid(
    row=0, column=2, padx=5
)
tb.Checkbutton(controls, text="Lowercase", variable=lower_var).grid(
    row=0, column=3, padx=5
)
tb.Checkbutton(controls, text="Digits", variable=digits_var).grid(
    row=0, column=4, padx=5
)
tb.Checkbutton(controls, text="Symbols", variable=symbols_var).grid(
    row=0, column=5, padx=5
)

tb.Button(frame, text="Generate", bootstyle=SUCCESS, command=generate_and_display).pack(
    pady=15
)

output_box = tb.Entry(frame, font=("Consolas", 14), width=50)
output_box.pack(pady=5)
output_box.config(state="readonly")

entropy_label = tb.Label(frame, text="Entropy: -- bits", font=("Segoe UI", 11))
entropy_label.pack(pady=3)

strength_label = tb.Label(frame, text="Strength: --", font=("Segoe UI", 11))
strength_label.pack(pady=3)

app.mainloop()
