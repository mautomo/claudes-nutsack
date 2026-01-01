---
name: shadcn-integrator
description: "Use this skill when the user needs to add or customize shadcn/ui components for Vandoko. Handles CLI installation from registries (shadcn, shadcnblocks, Aceternity), converts forwardRef to React 19 patterns, ensures OKLCH color compliance. Triggers: shadcn, add component, shadcn component, UI library, registry, button, dialog, dropdown."
---

# shadcn Integrator

Adds and configures shadcn/ui components for Vandoko apps with React 19 compliance.

## Quick Reference

| Registry | Command Prefix | API Key Required |
|----------|----------------|------------------|
| shadcn/ui | (none) | No |
| shadcnblocks | `@shadcnblocks/` | `SHADCNBLOCKS_API_KEY` |
| Aceternity UI | `@aceternity/` | `ACETERNITY_PRO_API_KEY` |

## Installation Workflow

### Step 1: Choose Target App

```bash
# Marketing site
cd apps/marketing

# Dashboard
cd apps/dashboard
```

### Step 2: Add Component

```bash
# Standard shadcn components
pnpm dlx shadcn@latest add button
pnpm dlx shadcn@latest add dialog
pnpm dlx shadcn@latest add dropdown-menu
pnpm dlx shadcn@latest add form
pnpm dlx shadcn@latest add table

# Multiple components at once
pnpm dlx shadcn@latest add button card input label

# Premium: shadcnblocks (requires API key)
pnpm dlx shadcn@latest add @shadcnblocks/hero-1
pnpm dlx shadcn@latest add @shadcnblocks/pricing-1

# Premium: Aceternity UI (requires API key)
pnpm dlx shadcn@latest add @aceternity/spotlight
pnpm dlx shadcn@latest add @aceternity/bento-grid
```

### Step 3: Convert to React 19

**Critical:** shadcn generates components with `forwardRef` which is deprecated in React 19.

#### Before (Generated Code)

```tsx
import * as React from "react"
import { forwardRef } from "react"

const Button = forwardRef<HTMLButtonElement, ButtonProps>(
  ({ className, variant, size, ...props }, ref) => {
    return (
      <button
        className={cn(buttonVariants({ variant, size, className }))}
        ref={ref}
        {...props}
      />
    )
  }
)
Button.displayName = "Button"

export { Button }
```

#### After (React 19 Pattern)

```tsx
import * as React from "react"

interface ButtonProps
  extends React.ButtonHTMLAttributes<HTMLButtonElement>,
    VariantProps<typeof buttonVariants> {
  ref?: React.Ref<HTMLButtonElement>
}

export function Button({ className, variant, size, ref, ...props }: ButtonProps) {
  return (
    <button
      className={cn(buttonVariants({ variant, size, className }))}
      ref={ref}
      {...props}
    />
  )
}
```

### Conversion Checklist

For each generated component:

```
- [ ] Remove `forwardRef` import
- [ ] Remove `forwardRef()` wrapper
- [ ] Add `ref?: React.Ref<ElementType>` to props interface
- [ ] Destructure `ref` from props
- [ ] Convert to named function export
- [ ] Remove `.displayName` assignment
- [ ] Verify ref is passed to correct element
```

### Step 4: Verify Colors

Check that component uses OKLCH tokens, not HSL:

```bash
# Search for hard-coded HSL (bad)
grep -n "hsl(" src/components/ui/button.tsx

# Should use design tokens
grep -n "bg-primary\|text-primary" src/components/ui/button.tsx
```

**If HSL found**, the component was generated before OKLCH migration. Update:

```tsx
// ❌ Old HSL pattern
className="bg-[hsl(222.2,47.4%,11.2%)]"

// ✅ OKLCH token pattern
className="bg-primary"
```

### Step 5: Validate

```bash
python .claude/skills/frontend-dev/scripts/validate-component.py src/components/ui/button.tsx
```

## Common Components

### Buttons

```bash
pnpm dlx shadcn@latest add button
```

Variants: `default`, `destructive`, `outline`, `secondary`, `ghost`, `link`

### Forms

```bash
pnpm dlx shadcn@latest add form input label textarea select checkbox radio-group switch
```

Uses React Hook Form + Zod validation.

### Dialogs & Modals

```bash
pnpm dlx shadcn@latest add dialog alert-dialog sheet drawer
```

### Navigation

```bash
pnpm dlx shadcn@latest add navigation-menu dropdown-menu menubar tabs
```

### Data Display

```bash
pnpm dlx shadcn@latest add table card badge avatar separator
```

### Feedback

```bash
pnpm dlx shadcn@latest add toast sonner alert progress skeleton
```

## Complex Component Conversion

### Components with Multiple forwardRef

Some components (like `Dialog`) have multiple forwarded refs:

```tsx
// Dialog has: DialogTrigger, DialogContent, DialogHeader, etc.
// Convert EACH one that uses forwardRef
```

### Components with Compound Pattern

```tsx
// Before
const Card = forwardRef<HTMLDivElement, CardProps>(...)
const CardHeader = forwardRef<HTMLDivElement, CardHeaderProps>(...)
const CardContent = forwardRef<HTMLDivElement, CardContentProps>(...)

// After - convert each
export function Card({ ref, className, ...props }: CardProps) { ... }
export function CardHeader({ ref, className, ...props }: CardHeaderProps) { ... }
export function CardContent({ ref, className, ...props }: CardContentProps) { ... }
```

### Radix Primitives

shadcn wraps Radix UI primitives. The Radix components themselves still use forwardRef internally, but **your wrapper component** should use React 19 pattern:

```tsx
// Radix primitive (leave as-is, it's a dependency)
import * as DialogPrimitive from "@radix-ui/react-dialog"

// Your wrapper (convert to React 19)
export function DialogContent({ ref, className, children, ...props }: DialogContentProps) {
  return (
    <DialogPrimitive.Portal>
      <DialogPrimitive.Overlay />
      <DialogPrimitive.Content ref={ref} className={cn(...)} {...props}>
        {children}
      </DialogPrimitive.Content>
    </DialogPrimitive.Portal>
  )
}
```

## Registry Configuration

Located in `apps/[app]/components.json`:

```json
{
  "$schema": "https://ui.shadcn.com/schema.json",
  "style": "new-york",
  "rsc": true,
  "tsx": true,
  "tailwind": {
    "config": "",
    "css": "src/app/globals.css",
    "baseColor": "neutral",
    "cssVariables": true
  },
  "aliases": {
    "components": "@/components",
    "utils": "@/lib/utils",
    "ui": "@/components/ui"
  },
  "registries": {
    "@shadcnblocks": {
      "url": "https://shadcnblocks.com/r/{name}.json",
      "headers": {
        "Authorization": "Bearer ${SHADCNBLOCKS_API_KEY}"
      }
    },
    "@aceternity": {
      "url": "https://ui.aceternity.com/registry/{name}.json",
      "headers": {
        "Authorization": "Bearer ${ACETERNITY_PRO_API_KEY}"
      }
    }
  }
}
```

## Troubleshooting

### "Component not found"

```bash
# List available components
pnpm dlx shadcn@latest add --help

# Check registry URL
cat components.json | grep url
```

### API Key Issues

```bash
# Set environment variable
export SHADCNBLOCKS_API_KEY=your_key_here
export ACETERNITY_PRO_API_KEY=your_key_here

# Or add to .env.local
echo "SHADCNBLOCKS_API_KEY=your_key" >> .env.local
```

### Component Already Exists

```bash
# Overwrite existing
pnpm dlx shadcn@latest add button --overwrite

# Check diff first
pnpm dlx shadcn@latest diff button
```

## Workflow Summary

```
1. cd apps/[marketing|dashboard]
2. pnpm dlx shadcn@latest add [component]
3. Open generated file in src/components/ui/
4. Convert forwardRef → React 19 pattern
5. Verify OKLCH tokens (no HSL)
6. Run validation script
7. Test component in app
```

## Checklist

```
- [ ] Correct app directory (marketing vs dashboard)
- [ ] Component installed via CLI
- [ ] forwardRef removed, ref as prop
- [ ] Named function export (not const)
- [ ] displayName removed
- [ ] Colors use design tokens (not HSL)
- [ ] Validation script passes
- [ ] Component renders correctly
```

---

**shadcn Integrator Skill v1.0** | December 2025
