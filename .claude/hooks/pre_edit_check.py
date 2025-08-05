#!/usr/bin/env python3
"""
Pre-edit checker for Zenbox project
Validates conditions before allowing file modifications
"""
import json
import sys
import os
from datetime import datetime

# Critical files that need extra care
CRITICAL_FILES = [
    'payment/',
    'auth/',
    'api/stripe/',
    'api/yousign/',
    '.env',
    'config/',
]

def is_critical_file(file_path):
    """Check if file is in critical path"""
    return any(critical in file_path.lower() for critical in CRITICAL_FILES)

def main():
    try:
        input_data = json.loads(sys.stdin.read())
    except json.JSONDecodeError as e:
        print(f"Error parsing input: {e}", file=sys.stderr)
        sys.exit(1)
    
    tool_input = input_data.get("tool_input", {})
    file_path = tool_input.get("file_path", "")
    
    # Log the edit attempt
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"📝 [{timestamp}] Editing: {file_path}", file=sys.stderr)
    
    # Check if it's a critical file
    if is_critical_file(file_path):
        print("⚠️  ATTENTION: Modification d'un fichier critique!", file=sys.stderr)
        print("  → Assurez-vous de tester les changements liés au paiement/auth", file=sys.stderr)
        print("  → Vérifiez la conformité PCI DSS et RGPD", file=sys.stderr)
    
    # Check if we're editing production config
    if '.env.production' in file_path or 'prod' in file_path:
        print("🚨 ALERTE: Modification de configuration production!", file=sys.stderr)
        print("  → Double-vérifiez les valeurs", file=sys.stderr)
        print("  → Ne jamais commiter de secrets", file=sys.stderr)
    
    # Remind about test files
    base_name = os.path.basename(file_path)
    if not ('test' in file_path or 'spec' in file_path):
        test_reminder = f"💡 N'oubliez pas de créer/mettre à jour les tests pour {base_name}"
        print(test_reminder, file=sys.stderr)

if __name__ == "__main__":
    main()