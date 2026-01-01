---
name: component-builder
description: "Use this skill when the user needs to create new React components from scratch for Vandoko. Scaffolds functional components with React 19 patterns (ref as prop), TypeScript interfaces, proper file structure. Triggers: create component, new component, scaffold component, build component, make component."
---

# Component Builder

Scaffolds React components following Vandoko patterns.

## Quick Scaffold

### Server Component (Default)

```tsx
import { cn } from '@/lib/utils';

interface {ComponentName}Props {
  className?: string;
  children?: React.ReactNode;
  ref?: React.Ref<HTMLDivElement>;
}

export function {ComponentName}({ className, children, ref }: {ComponentName}Props) {
  return (
    <div ref={ref} className={cn('', className)}>
      {children}
    </div>
  );
}
```

### Client Component

```tsx
'use client';

import { useState } from 'react';
import { cn } from '@/lib/utils';

interface {ComponentName}Props {
  className?: string;
  ref?: React.Ref<HTMLDivElement>;
}

export function {ComponentName}({ className, ref }: {ComponentName}Props) {
  const [state, setState] = useState(false);

  return (
    <div ref={ref} className={cn('', className)}>
      <button onClick={() => setState(!state)}>Toggle</button>
    </div>
  );
}
```

## Workflow

### 1. Determine Component Type

| Need | Type | Directive |
|------|------|-----------|
| Static content | Server | None |
| Hooks (useState, useEffect) | Client | `'use client'` |
| Event handlers (onClick) | Client | `'use client'` |
| Browser APIs | Client | `'use client'` |

### 2. Determine Location

```
Marketing site component → apps/marketing/src/components/
Dashboard component     → apps/dashboard/src/components/
Shared component        → packages/ui/src/components/
```

**Category folders:**
- `ui/` — Base UI primitives
- `layout/` — Navigation, sidebar, footer
- `sections/` — Marketing page sections
- `widgets/` — Dashboard widgets
- `forms/` — Form components

### 3. Create File

File naming: `kebab-case.tsx`
```
ComponentName → component-name.tsx
MetricCard → metric-card.tsx
AIInsights → ai-insights.tsx
```

### 4. Write Component

1. Add `'use client'` if needed (see table above)
2. Import dependencies
3. Define props interface: `interface {ComponentName}Props`
4. Include `ref?: React.Ref<ElementType>` in props
5. Export named function: `export function {ComponentName}()`
6. Use `cn()` for className merging

### 5. Validate

```bash
python .claude/skills/frontend-dev/scripts/validate-component.py <path>
```

## Component Patterns by Category

### UI Primitive

```tsx
import { cn } from '@/lib/utils';
import { cva, type VariantProps } from 'class-variance-authority';

const badgeVariants = cva(
  'inline-flex items-center rounded-full px-2.5 py-0.5 text-xs font-semibold',
  {
    variants: {
      variant: {
        default: 'bg-primary text-primary-foreground',
        secondary: 'bg-secondary text-secondary-foreground',
        destructive: 'bg-destructive text-destructive-foreground',
        outline: 'border border-border text-foreground',
      },
    },
    defaultVariants: {
      variant: 'default',
    },
  }
);

interface BadgeProps
  extends React.HTMLAttributes<HTMLDivElement>,
    VariantProps<typeof badgeVariants> {
  ref?: React.Ref<HTMLDivElement>;
}

export function Badge({ className, variant, ref, ...props }: BadgeProps) {
  return (
    <div ref={ref} className={cn(badgeVariants({ variant }), className)} {...props} />
  );
}
```

### Dashboard Widget

```tsx
import { cn } from '@/lib/utils';
import { Card, CardHeader, CardTitle, CardContent } from '@/components/ui/card';

interface WidgetProps {
  title: string;
  children: React.ReactNode;
  className?: string;
  action?: React.ReactNode;
  ref?: React.Ref<HTMLDivElement>;
}

export function Widget({ title, children, className, action, ref }: WidgetProps) {
  return (
    <Card ref={ref} className={cn('', className)}>
      <CardHeader className="flex flex-row items-center justify-between">
        <CardTitle className="text-sm font-medium">{title}</CardTitle>
        {action}
      </CardHeader>
      <CardContent>{children}</CardContent>
    </Card>
  );
}
```

### Marketing Section

```tsx
import { cn } from '@/lib/utils';

interface SectionProps {
  id?: string;
  title: string;
  subtitle?: string;
  children: React.ReactNode;
  className?: string;
  ref?: React.Ref<HTMLElement>;
}

export function Section({ id, title, subtitle, children, className, ref }: SectionProps) {
  return (
    <section id={id} ref={ref} className={cn('py-16 md:py-24', className)}>
      <div className="container mx-auto px-4">
        <div className="mx-auto max-w-2xl text-center">
          <h2 className="text-3xl font-bold tracking-tight text-foreground sm:text-4xl">
            {title}
          </h2>
          {subtitle && (
            <p className="mt-4 text-lg text-muted-foreground">{subtitle}</p>
          )}
        </div>
        <div className="mt-12">{children}</div>
      </div>
    </section>
  );
}
```

## Checklist

```
- [ ] File: kebab-case.tsx
- [ ] Component: PascalCase named export
- [ ] Props interface with ref?: React.Ref<T>
- [ ] 'use client' only if hooks/events/browser APIs
- [ ] cn() for className merging
- [ ] Design tokens (no hard-coded colors)
- [ ] Ran validation script
```

---

**Component Builder Skill v1.0** | December 2025
