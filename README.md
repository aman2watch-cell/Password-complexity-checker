# 🔐 Password Complexity Checker

A simple Python script that evaluates the strength of a password based on various security criteria. Ideal for understanding how your password holds up against common safety rules.

## 🚀 Features

- Checks password length (minimum 8 characters)
- Validates presence of:
  - Uppercase letters
  - Lowercase letters
  - Digits
  - Special characters
- Provides a strength rating from **Very Weak** to **Very Strong**
- Displays analysis with ✅/❌ indicators for clarity

## 💻 Usage

Run the script in a terminal:

```bash
python TASK3.py
```

You’ll be prompted to enter a password, and the tool will analyze its strength.

### Example

```bash
=== Password Strength Checker ===
Enter a password to check: Pass123!
Password Analysis:
- Length >= 8: ✅
- Contains uppercase: ✅
- Contains lowercase: ✅
- Contains digit: ✅
- Contains special char: ✅

🔐 Password Strength: Very Strong
```

## 🐞 Notes

Make sure to correct this line at the bottom of your script:

```python
if __name__ == "_main_":
```

Change it to:

```python
if __name__ == "__main__":
```

This will ensure the script runs correctly.

## 📁 File Structure

- `TASK3.py` – Python script containing the password strength checker logic

## 📄 License

This project is open-source and free to use for educational purposes. Feel free to fork, modify, and share!
