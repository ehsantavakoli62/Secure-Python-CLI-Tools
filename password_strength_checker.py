# password_strength_checker.py
# ابزار بررسی قدرت رمز عبور / Password Strength Checker Tool

import re # ماژول عبارات با قاعده / Regular Expression module

# --- ۱. تعریف ثابت‌های امتیازدهی / 1. Define Scoring Constants ---
# حداقل طول توصیه شده / Recommended minimum length
MIN_LENGTH = 12 
# امتیاز برای هر معیار (مجموعاً 5 معیار اصلی = 125 امتیاز) / Score per criteria
SCORE_PER_CRITERIA = 25 
# توجه: امتیاز نهایی 125 است (طول + 4 نوع کاراکتر).

def check_password_strength(password: str) -> str:
    """
    بررسی قدرت یک رمز عبور بر اساس معیارهای استاندارد و تعیین سطح آن.
    Checks a password's strength against standard criteria and determines its level.
    """
    score = 0

    # ۱. طول رمز عبور (امتیاز اولیه) / 1. Password Length (Initial Score)
    # اگر طول مناسب باشد، 12.5 امتیاز اولیه می‌گیرد.
    if len(password) >= MIN_LENGTH:
        score += SCORE_PER_CRITERIA * 0.5 
        
    # ۲. حروف بزرگ (A-Z) / 2. Uppercase
    # re.search(r"[A-Z]", password) -> پیدا کردن حداقل یک حرف بزرگ
    if re.search(r"[A-Z]", password):
        score += SCORE_PER_CRITERIA
        
    # ۳. حروف کوچک (a-z) / 3. Lowercase
    # re.search(r"[a-z]", password) -> پیدا کردن حداقل یک حرف کوچک
    if re.search(r"[a-z]", password):
        score += SCORE_PER_CRITERIA
        
    # ۴. اعداد (0-9) / 4. Digits
    # re.search(r"[0-9]", password) -> پیدا کردن حداقل یک عدد
    if re.search(r"[0-9]", password):
        score += SCORE_PER_CRITERIA
        
    # ۵. کاراکترهای خاص (!@#...) / 5. Special Characters
    # re.search(r"[^a-zA-Z0-9\s]", password) -> پیدا کردن هر کاراکتری که حرف، عدد یا فاصله نباشد.
    # , and ^]
    if re.search(r"[^a-zA-Z0-9\s]", password):
         score += SCORE_PER_CRITERIA
         
    # ۶. طول کافی (بیش از 12) / 6. Sufficient Length (Over 12)
    # امتیاز اضافی برای طول‌های بیشتر
    if len(password) > 12:
        score += SCORE_PER_CRITERIA * 0.5 
        
    
    # --- تعیین سطح قدرت بر اساس امتیاز نهایی (Max Score: 125) ---
    max_score = 125
    
    if score == max_score:
        level = "Excellent"
    elif score >= 100:
        level = "Strong"
    elif score >= 75:
        level = "Medium"
    elif score >= 50:
        level = "Weak"
    else:
        level = "Very Weak"
        
    return f"{level} (Score: {score}/{max_score})"


# --- مثال‌های تست و نقطه ورود برنامه / Test Examples and Entry Point ---
if __name__ == "__main__":
    test_passwords = [
        "123456",                      # Very Weak
        "password",                    # Weak
        "MyPass123",                   # Medium
        "StrongP@ss12",                # Strong
        "ThisIsAVeryStrongP@ssw0rd!"   # Excellent
    ]

    print("--- Password Strength Check ---")
    for p in test_passwords:
        strength = check_password_strength(p)
        print(f"Password: '{p}' -> Strength: {strength}")
