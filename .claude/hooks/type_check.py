#!/usr/bin/env python3
"""
Type checker hook for Zenbox project
Automatically runs TypeScript checks after file edits
"""
import json
import sys
import subprocess
import re
import os

def main():
    try:
        input_data = json.loads(sys.stdin.read())
    except json.JSONDecodeError as e:
        print(f"Error parsing input: {e}", file=sys.stderr)
        sys.exit(1)
    
    tool_input = input_data.get("tool_input", {})
    file_path = tool_input.get("file_path", "")
    
    # Only check TypeScript/TSX files
    if not re.search(r"\.(ts|tsx)$", file_path):
        return
    
    # Check if we're in a Next.js project
    if not os.path.exists("package.json"):
        return
    
    print(f"🔍 Running TypeScript checks on {file_path}...", file=sys.stderr)
    
    try:
        # Run TypeScript compiler check
        result = subprocess.run(
            ["npx", "tsc", "--noEmit", "--skipLibCheck", file_path],
            capture_output=True,
            text=True,
            timeout=30
        )
        
        if result.returncode != 0:
            print("⚠️  TypeScript errors detected:", file=sys.stderr)
            if result.stdout:
                print(result.stdout, file=sys.stderr)
            if result.stderr:
                print(result.stderr, file=sys.stderr)
            print("\n💡 Claude Code will fix these errors in the next iteration", file=sys.stderr)
            sys.exit(2)
        else:
            print("✅ TypeScript checks passed", file=sys.stderr)
            
    except subprocess.TimeoutExpired:
        print("⏰ TypeScript check timed out", file=sys.stderr)
    except Exception as e:
        print(f"❌ Error running TypeScript check: {e}", file=sys.stderr)

if __name__ == "__main__":
    main()