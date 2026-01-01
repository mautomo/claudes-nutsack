# Quality Checklist

Complete validation criteria for frontend components.

## Pre-Development Checklist

```
[ ] Task scope clearly defined
[ ] Target app identified (marketing/dashboard/ui)
[ ] Existing patterns reviewed (find similar components)
[ ] Design tokens identified (no custom colors needed)
```

## Component Structure

```
[ ] File name: kebab-case (e.g., metric-card.tsx)
[ ] Component name: PascalCase (e.g., MetricCard)
[ ] Named export used (not default export)
[ ] Props interface defined with TypeScript
[ ] ref prop typed as React.Ref<ElementType>
[ ] className prop available for customization
```

## React 19 Compliance

```
[ ] NO forwardRef usage
[ ] ref passed as regular prop
[ ] Server component by default
[ ] 'use client' only when required:
    [ ] Uses React hooks (useState, useEffect, etc.)
    [ ] Uses event handlers (onClick, onChange, etc.)
    [ ] Accesses browser APIs (window, document, etc.)
```

## TypeScript

```
[ ] Props interface exported if needed externally
[ ] All props typed (no implicit any)
[ ] Generic types used where appropriate
[ ] Event handlers properly typed
[ ] Return type inferred (explicit only when complex)
```

## Styling

```
[ ] Uses cn() utility for className merging
[ ] Design tokens used (not hard-coded colors)
[ ] Dark mode considered (uses semantic tokens)
[ ] Responsive design applied (sm:, md:, lg:)
[ ] No inline styles unless dynamic values
```

## Design Token Usage

```
[ ] Background: bg-background, bg-card, bg-muted
[ ] Text: text-foreground, text-muted-foreground
[ ] Borders: border-border, border-input
[ ] Brand colors: var(--color-brand-accent-*)
[ ] No hex colors (#xxx)
[ ] No rgb/rgba colors
[ ] No Tailwind color palette (gray-500, blue-600, etc.)
```

## Accessibility

```
[ ] Semantic HTML elements used
[ ] Interactive elements are focusable
[ ] ARIA labels on icon-only buttons
[ ] Form inputs have associated labels
[ ] Color contrast meets WCAG 2.1 AA
[ ] Focus states visible
[ ] Error states announced to screen readers
```

## Performance

```
[ ] Server component when possible
[ ] Client boundary minimized
[ ] Images use next/image
[ ] Heavy computations memoized
[ ] No unnecessary re-renders
```

## Testing Readiness

```
[ ] Component has data-testid where needed
[ ] Props allow controlled testing
[ ] Loading/error states implemented
[ ] Edge cases handled (empty data, long text)
```

## Documentation

```
[ ] Complex props documented with JSDoc
[ ] Usage example in mind
[ ] Edge cases noted
```

## Final Validation

```bash
# Run component validator
python .claude/skills/frontend-dev/scripts/validate-component.py <path>

# TypeScript check
pnpm tsc --noEmit

# Lint check  
pnpm lint

# Build verification
pnpm build
```

## Common Issues & Fixes

### Issue: forwardRef still in code
```diff
- const Button = forwardRef<HTMLButtonElement, ButtonProps>((props, ref) => {
+ export function Button({ ref, ...props }: ButtonProps) {
```

### Issue: Default export
```diff
- export default function Component() {}
+ export function Component() {}
```

### Issue: Hard-coded colors
```diff
- className="bg-[#00e5ff]"
+ className="bg-[var(--color-brand-accent-cyan)]"

- className="text-gray-500"
+ className="text-muted-foreground"
```

### Issue: Missing 'use client' with hooks
```diff
+ 'use client';
+ 
  import { useState } from 'react';
```

### Issue: Unnecessary 'use client'
```diff
- 'use client';
- 
  // Component with no hooks, events, or browser APIs
  export function StaticCard() { ... }
```

## Severity Levels

| Level | Description | Action |
|-------|-------------|--------|
| 🔴 Critical | Breaks functionality or violates React 19 | Must fix |
| 🟡 Warning | Suboptimal but functional | Should fix |
| 🟢 Info | Style/convention suggestion | Consider fixing |

### Critical Issues
- forwardRef usage
- Missing 'use client' with hooks
- TypeScript errors
- Build failures

### Warnings
- Hard-coded colors
- Missing accessibility attributes
- Default exports
- Unnecessary 'use client'

### Info
- Could use more semantic HTML
- Consider extracting to shared component
- Opportunity for server component
