import re 

def check_password_(password: str):
    score = 0
    feedback  = []
    # Length Check
    if len(password) >=12:
        score += 2
    elif len(password) >= 8:
        score += 1
        feedback.append('Password is not good please make it 12 character long')
    else:
        feedback.append('Password Should be at least 8 characters long.')
        
    # uppercase Letters
    if re.search(r'[A-Z]',password):
        score += 1
    else:
        feedback.append('Add Uppercase letters.')
        
    
    # Lowercase Letters
    if re.search(r'[a-z]',password):
        score += 1
    else:
        feedback.append("Add lowercase letters.")
    
    # Digits
    if re.search(r'\d',password):
        score += 1
    else:
        feedback.append("Add numbers")
        

    # special charaters
    if re.search(r'[@$!%*?&.,#^+=\-/~`]',password):
        score += 1
    else:
        feedback.append("Add special characters like !, @, #, etc.")
        
    # check common patterns
    common_passwords = ['password', '123456', 'qwerty', 'letmein', 'admin']
    if password.lower() in common_passwords:
        feedback.append('Your password too common.')
        
    
    # final verdict
    if score >= 6:
        verdict = "Strong"
        feedback.append('Your password is good and enough to protect')
    elif score >= 4:
        verdict = 'Medium'
    else:
        verdict = 'Weak'
        
    return {
        "score":score,
        "verdict": verdict,
        "feedback": feedback
    }