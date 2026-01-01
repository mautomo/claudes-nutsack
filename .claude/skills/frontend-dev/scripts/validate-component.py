#!/usr/bin/env python3
"""
Vandoko Component Validator
Validates React 19 + TypeScript + Design Token compliance.

Usage:
    python validate-component.py <component-path>
    python validate-component.py apps/dashboard/src/components/widgets/metric-card.tsx
"""

import sys
import re
from pathlib import Path
from dataclasses import dataclass
from typing import List, Tuple

@dataclass
class ValidationResult:
    level: str  # 'critical', 'warning', 'info'
    message: str
    line: int = 0
    suggestion: str = ""

def validate_component(file_path: str) -> List[ValidationResult]:
    """Validate a React component file."""
    results = []
    path = Path(file_path)
    
    if not path.exists():
        return [ValidationResult('critical', f"File not found: {file_path}")]
    
    if not path.suffix == '.tsx':
        return [ValidationResult('warning', f"Expected .tsx file, got {path.suffix}")]
    
    content = path.read_text(encoding='utf-8')
    lines = content.split('\n')
    
    # Check file naming
    if not re.match(r'^[a-z][a-z0-9-]*\.tsx$', path.name):
        results.append(ValidationResult(
            'warning',
            f"File name should be kebab-case: {path.name}",
            suggestion="Rename to kebab-case (e.g., my-component.tsx)"
        ))
    
    # Check for forwardRef (Critical - React 19)
    for i, line in enumerate(lines, 1):
        if 'forwardRef' in line:
            results.append(ValidationResult(
                'critical',
                "forwardRef is deprecated in React 19",
                line=i,
                suggestion="Pass ref as a regular prop instead"
            ))
    
    # Check for default export
    if re.search(r'export\s+default\s+', content):
        results.append(ValidationResult(
            'warning',
            "Using default export",
            suggestion="Use named exports: export function ComponentName()"
        ))
    
    # Check for hard-coded colors
    hex_colors = re.findall(r'#[0-9a-fA-F]{3,8}', content)
    if hex_colors:
        results.append(ValidationResult(
            'warning',
            f"Hard-coded hex colors found: {', '.join(set(hex_colors))}",
            suggestion="Use design tokens: var(--color-brand-accent-*) or semantic classes"
        ))
    
    # Check for Tailwind color palette
    tailwind_colors = re.findall(r'(?:bg|text|border|ring)-(?:gray|red|blue|green|yellow|purple|pink|indigo|orange)-\d{2,3}', content)
    if tailwind_colors:
        results.append(ValidationResult(
            'warning',
            f"Tailwind color palette used: {', '.join(set(tailwind_colors))}",
            suggestion="Use semantic tokens: bg-background, text-foreground, text-muted-foreground"
        ))
    
    # Check for hooks without 'use client'
    has_hooks = bool(re.search(r'use(?:State|Effect|Ref|Context|Callback|Memo|Reducer|LayoutEffect)\s*[(<]', content))
    has_use_client = content.strip().startswith("'use client'") or content.strip().startswith('"use client"')
    
    if has_hooks and not has_use_client:
        results.append(ValidationResult(
            'critical',
            "React hooks used without 'use client' directive",
            line=1,
            suggestion="Add 'use client' at the top of the file"
        ))
    
    # Check for event handlers without 'use client'
    has_events = bool(re.search(r'on(?:Click|Change|Submit|Focus|Blur|KeyDown|KeyUp|MouseEnter|MouseLeave)\s*=', content))
    if has_events and not has_use_client:
        results.append(ValidationResult(
            'critical',
            "Event handlers used without 'use client' directive",
            line=1,
            suggestion="Add 'use client' at the top of the file"
        ))
    
    # Check for unnecessary 'use client'
    if has_use_client and not has_hooks and not has_events:
        # Check for browser APIs
        browser_apis = re.search(r'\b(?:window|document|localStorage|sessionStorage|navigator)\b', content)
        if not browser_apis:
            results.append(ValidationResult(
                'info',
                "'use client' may not be necessary",
                suggestion="Consider making this a server component if no client features are needed"
            ))
    
    # Check for props interface
    if not re.search(r'interface\s+\w+Props', content):
        results.append(ValidationResult(
            'info',
            "No Props interface found",
            suggestion="Define interface ComponentNameProps for type safety"
        ))
    
    # Check for ref prop type
    if 'ref?' in content or 'ref:' in content:
        if not re.search(r'React\.Ref<', content):
            results.append(ValidationResult(
                'warning',
                "ref prop may not be properly typed",
                suggestion="Type as React.Ref<HTMLElementType>"
            ))
    
    # Check for cn() utility usage
    if 'className' in content and 'cn(' not in content:
        # Only warn if there's conditional className logic
        if re.search(r'className\s*=\s*\{.*\?', content) or re.search(r'className\s*=\s*`', content):
            results.append(ValidationResult(
                'info',
                "Consider using cn() utility for className merging",
                suggestion="import { cn } from '@/lib/utils'"
            ))
    
    # Check for accessibility
    icon_buttons = re.findall(r'<(?:button|Button)[^>]*>[\s\n]*<(?:Icon|Lucide|svg)[^>]*>[\s\n]*</(?:button|Button)>', content, re.IGNORECASE)
    if icon_buttons:
        if 'aria-label' not in content:
            results.append(ValidationResult(
                'warning',
                "Icon-only buttons found without aria-label",
                suggestion="Add aria-label to describe the button action"
            ))
    
    return results

def format_results(results: List[ValidationResult], file_path: str) -> str:
    """Format validation results for display."""
    if not results:
        return f"✅ {file_path}: All checks passed!"
    
    output = [f"\n📋 Validation Results for {file_path}\n"]
    
    critical = [r for r in results if r.level == 'critical']
    warnings = [r for r in results if r.level == 'warning']
    info = [r for r in results if r.level == 'info']
    
    if critical:
        output.append("🔴 CRITICAL Issues:")
        for r in critical:
            line_info = f" (line {r.line})" if r.line else ""
            output.append(f"   • {r.message}{line_info}")
            if r.suggestion:
                output.append(f"     → {r.suggestion}")
    
    if warnings:
        output.append("\n🟡 Warnings:")
        for r in warnings:
            line_info = f" (line {r.line})" if r.line else ""
            output.append(f"   • {r.message}{line_info}")
            if r.suggestion:
                output.append(f"     → {r.suggestion}")
    
    if info:
        output.append("\n🟢 Info:")
        for r in info:
            output.append(f"   • {r.message}")
            if r.suggestion:
                output.append(f"     → {r.suggestion}")
    
    # Summary
    output.append(f"\n📊 Summary: {len(critical)} critical, {len(warnings)} warnings, {len(info)} info")
    
    if critical:
        output.append("❌ Component has critical issues that must be fixed")
    elif warnings:
        output.append("⚠️ Component has warnings that should be addressed")
    else:
        output.append("✅ Component passes critical and warning checks")
    
    return '\n'.join(output)

def main():
    if len(sys.argv) < 2:
        print("Usage: python validate-component.py <component-path>")
        print("Example: python validate-component.py apps/dashboard/src/components/widgets/metric-card.tsx")
        sys.exit(1)
    
    file_path = sys.argv[1]
    results = validate_component(file_path)
    print(format_results(results, file_path))
    
    # Exit with error code if critical issues found
    critical_count = sum(1 for r in results if r.level == 'critical')
    sys.exit(1 if critical_count > 0 else 0)

if __name__ == '__main__':
    main()
