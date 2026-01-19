import re


def phishing_detect_(email_content):
    result ={
        'is_phishing': False,
        'flags': []
    }
    
    # patterns to check
    suspicious_keywords = [
        r"verify\s+your\s+account",
        r"click\s+here",
        r"urgent\s+action\s+required",
        r"login\s+to\s+your\s+account",
        r"update\s+payment",
        r"congratulations",
        r"you\s+have\s+won"
    ]
    
    suspicious_links = re.findall(r'https?://[^\s"]+',email_content)
    ip_links = [link for link in suspicious_links if re.match(r'https?://\d+\.\d+\.\d+\.\d+',link)]
    
    
    # check keywords 
    for pattern in suspicious_keywords:
        if re.search(pattern, email_content, re.IGNORECASE):
            result['is_phishing'] = True
            result['flags'].append(f"Suspicious phrase found: '{pattern}'")
            
    # check links
    if ip_links:
        result["is_phishing"] = True
        result['flags'].append("Email contains IP-based links")
        
    # check suspicious attachment (simple flag)
    if any(ext in email_content.lower() for ext in ['.exe','.src','.js','.bat']):
        result['is_phishing'] = True
        result['flags'].append("Email mentions suspicious attachment types")
    
    return result
        

