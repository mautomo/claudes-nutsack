---
name: frontend-dev
description: "Use this skill when the user needs frontend development for Vandoko's Next.js monorepo (marketing site + dashboard). Coordinates component creation, page building, styling, and UI implementation. Applies React 19 patterns (ref as prop, no forwardRef), server-first components, Tailwind 4 with OKLCH design tokens. Triggers: frontend, component, UI, page, layout, interface, dashboard, marketing site, styling, design system, create component, build page, add feature."
---

# Frontend Development Orchestrator

Coordinates frontend tasks for Vandoko's Next.js 16 monorepo. Routes to specialized skills based on task type.

## Quick Reference

| Task Type | Skill | When to Use |
|-----------|-------|-------------|
| New component | `component-builder` | Creating React components from scratch |
| Styling/theming | `styling-expert` | Design tokens, Tailwind, CSS customization |
| shadcn components | `shadcn-integrator` | Adding/customizing shadcn/ui components |
| Animations | `animation-specialist` | Framer Motion, transitions, micro-interactions |
| Testing | `testing-specialist` | Component tests, integration tests |

## Project Structure

```
apps/
├── marketing/     # Public site (plasma template base)
└── dashboard/     # Investor demo → Supabase auth (phased)
packages/
└── ui/            # Shared components + design tokens
```

## Critical Patterns (React 19 + Tailwind 4)

**Always enforce:**
1. `ref` as prop — NO `forwardRef`
2. Server components default — `'use client'` only when needed
3. Named exports — NO default exports
4. OKLCH color space — use design tokens, not hex/rgb
5. kebab-case files → PascalCase components

## Workflow

### 1. Classify Task

Determine task type and route appropriately:

- **New component from scratch** → Read `component-builder` skill
- **Add/customize shadcn component** → Read `shadcn-integrator` skill
- **Styling, tokens, theming** → Read `styling-expert` skill
- **Animations, transitions** → Read `animation-specialist` skill
- **Tests** → Read `testing-specialist` skill
- **Simple task** → Execute directly using patterns below

### 2. Determine Target App

```
Marketing site? → apps/marketing/src/
Dashboard app?  → apps/dashboard/src/
Shared?         → packages/ui/src/
```

### 3. Execute with Validation

After creating/modifying components:

```bash
# Validate React 19 + TypeScript compliance
python .claude/skills/frontend-dev/scripts/validate-component.py <component-path>

# Check design token usage
grep -r "oklch\|--color-" <file-path>
```

## Component Template (Quick Reference)

```tsx
import { cn } from '@/lib/utils';

interface ComponentNameProps {
  className?: string;
  children?: React.ReactNode;
  ref?: React.Ref<HTMLDivElement>;  // React 19: ref as prop
}

export function ComponentName({ className, children, ref }: ComponentNameProps) {
  return (
    <div ref={ref} className={cn('', className)}>
      {children}
    </div>
  );
}
```

Add `'use client'` only for: hooks, event handlers, browser APIs.

## Design Tokens (Quick Reference)

```css
/* Brand accents (apps/marketing/src/app/globals.css) */
--brand-accent-cyan: oklch(0.85 0.17 195);
--brand-accent-magenta: oklch(0.58 0.25 330);
--brand-accent-blue: oklch(0.55 0.22 260);

/* Tailwind 4 aliases available in @theme block */
--color-brand-accent-cyan: var(--brand-accent-cyan);

/* Usage in Tailwind - either convention works */
bg-[var(--brand-accent-cyan)]
bg-[var(--color-brand-accent-cyan)]
from-[var(--brand-accent-cyan)] to-[var(--brand-accent-magenta)]
```

See `references/design-tokens.md` for complete token reference.

## Quality Checklist

Copy this checklist for complex tasks:

```
Component Progress:
- [ ] Determined target app (marketing/dashboard/ui)
- [ ] React 19 patterns (ref as prop, no forwardRef)
- [ ] Server component unless 'use client' required
- [ ] TypeScript interfaces defined
- [ ] Design tokens used (no hard-coded colors)
- [ ] Accessibility verified (ARIA, semantic HTML)
- [ ] File naming: kebab-case
- [ ] Component naming: PascalCase
- [ ] Named export (not default)
- [ ] Ran validation script
```

## Reference Files

Load these as needed:

- `references/react-19-patterns.md` — React 19 specifics, migration from forwardRef
- `references/design-tokens.md` — Complete OKLCH token reference
- `references/component-templates.md` — Reusable component patterns
- `references/quality-checklist.md` — Full validation criteria

## shadcn CLI Registries

Configured in `apps/marketing/components.json` and `apps/dashboard/components.json`:

```bash
# Standard shadcn components
pnpm dlx shadcn@latest add button dialog dropdown-menu

# Premium shadcnblocks (requires SHADCNBLOCKS_API_KEY)
pnpm dlx shadcn@latest add @shadcnblocks/hero-1

# Aceternity UI (requires ACETERNITY_PRO_API_KEY)
pnpm dlx shadcn@latest add @aceternity/spotlight
```

After adding, run `shadcn-integrator` skill to convert forwardRef → React 19.

---

**Vandoko Frontend Dev Skill v1.2** | December 2025
