#!/usr/bin/env python3
"""
RGPD compliance checker for Zenbox project
Checks for potential GDPR violations in code
"""
import json
import sys
import re
import os

# RGPD sensitive patterns to check
SENSITIVE_PATTERNS = [
    # Personal data without encryption
    (r'(email|password|phone|address)\s*:\s*["\'].*["\'](?!.*encrypt)', 
     "Données personnelles stockées sans chiffrement"),
    
    # Cookies without consent
    (r'document\.cookie\s*=(?!.*consent)', 
     "Cookie défini sans vérification du consentement"),
    
    # Local storage of personal data
    (r'localStorage\.setItem\(["\'](?:email|name|phone|address)', 
     "Données personnelles dans localStorage - utiliser sessionStorage ou chiffrer"),
    
    # Missing data retention policy
    (r'new Date\(\)\.getTime\(\)(?!.*retention|ttl|expiry)', 
     "Pas de politique de rétention des données définie"),
    
    # Analytics without anonymization
    (r'gtag\(|analytics\.track\((?!.*anonymize)', 
     "Analytics sans anonymisation des données"),
    
    # Form without privacy notice
    (r'<form(?!.*privacy-notice).*</form>', 
     "Formulaire sans mention de politique de confidentialité"),
]

# Files to check
RELEVANT_EXTENSIONS = ['.ts', '.tsx', '.js', '.jsx']

def check_file_content(file_path, content):
    """Check file content for RGPD violations"""
    violations = []
    
    for pattern, message in SENSITIVE_PATTERNS:
        matches = re.finditer(pattern, content, re.IGNORECASE | re.DOTALL)
        for match in matches:
            line_num = content[:match.start()].count('\n') + 1
            violations.append({
                'line': line_num,
                'message': message,
                'snippet': match.group(0)[:50] + '...' if len(match.group(0)) > 50 else match.group(0)
            })
    
    return violations

def main():
    try:
        input_data = json.loads(sys.stdin.read())
    except json.JSONDecodeError as e:
        print(f"Error parsing input: {e}", file=sys.stderr)
        sys.exit(1)
    
    tool_input = input_data.get("tool_input", {})
    file_path = tool_input.get("file_path", "")
    content = tool_input.get("content", "") or tool_input.get("new_string", "")
    
    # Only check relevant files
    if not any(file_path.endswith(ext) for ext in RELEVANT_EXTENSIONS):
        return
    
    # Skip test files
    if 'test' in file_path or 'spec' in file_path:
        return
    
    print(f"🔒 Vérification RGPD de {file_path}...", file=sys.stderr)
    
    violations = check_file_content(file_path, content)
    
    if violations:
        print("\n⚠️  Problèmes RGPD potentiels détectés:", file=sys.stderr)
        for v in violations:
            print(f"  Ligne {v['line']}: {v['message']}", file=sys.stderr)
            print(f"    → {v['snippet']}", file=sys.stderr)
        print("\n💡 Assurez-vous de respecter les exigences RGPD du projet", file=sys.stderr)
    else:
        print("✅ Aucun problème RGPD évident détecté", file=sys.stderr)

if __name__ == "__main__":
    main()