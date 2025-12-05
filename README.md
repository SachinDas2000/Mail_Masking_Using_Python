# 📧 Email Masking Function (Python)

This project contains a simple Python function that **masks an email
address** for privacy by replacing characters (except the first one)
before the `@` symbol with `"x"`.

## 🚀 Features

-   Retains the **first character** of the email username.
-   Replaces all characters before `@` (except the first) with `"x"`.
-   Keeps the **original domain**.
-   Beginner-friendly code.

## 🧩 Example

**Input:**

    dassachin619@gmail.com

**Output:**

    dxxxxxxxxxx@gmail.com

## 📌 Code

``` python
def masking(string):
    new_string=""
    new_string += string[0]
    for i in range(1, len(string)):
        if string[i] == "@":
            break
        else:
            new_string += "x"
    new_string += string[string.index('@'):]
    return new_string

string = "dassachin619@gmail.com"
print(masking(string))
```

## 🛠️ Usage

    python mask_email.py

## 💡 Future Improvements

-   Custom mask character
-   Partial masking options
-   Email validation
