# React 19 Patterns for Vandoko

## Critical: ref as Prop (No forwardRef)

React 19 eliminates `forwardRef`. Pass `ref` directly as a prop.

### ❌ Legacy Pattern (Do NOT Use)

```tsx
// WRONG - forwardRef is deprecated in React 19
const Button = forwardRef<HTMLButtonElement, ButtonProps>((props, ref) => {
  return <button ref={ref} {...props} />;
});
```

### ✅ React 19 Pattern (ALWAYS Use)

```tsx
// CORRECT - ref as prop
interface ButtonProps {
  className?: string;
  children?: React.ReactNode;
  ref?: React.Ref<HTMLButtonElement>;
}

export function Button({ className, children, ref }: ButtonProps) {
  return (
    <button ref={ref} className={className}>
      {children}
    </button>
  );
}
```

## Server Components (Default)

All components are server components by default. Only add `'use client'` when required.

### When to Add 'use client'

| Trigger | Example |
|---------|---------|
| React hooks | `useState`, `useEffect`, `useRef`, `useContext` |
| Event handlers | `onClick`, `onChange`, `onSubmit` |
| Browser APIs | `window`, `document`, `localStorage` |
| Client-only libraries | Framer Motion animations, some chart libs |

### Server Component Benefits

- Zero JS bundle impact
- Direct database/API access
- Async/await at component level
- Better SEO and initial load

### Pattern: Hybrid Components

When only part of a component needs client features:

```tsx
// feature-card.tsx (Server Component)
import { FeatureCardClient } from './feature-card-client';

export async function FeatureCard({ featureId }: { featureId: string }) {
  const data = await fetchFeatureData(featureId);  // Server-side fetch
  
  return (
    <div className="rounded-lg border p-4">
      <h3>{data.title}</h3>
      <FeatureCardClient data={data} />  {/* Client portion */}
    </div>
  );
}
```

```tsx
// feature-card-client.tsx (Client Component)
'use client';

import { useState } from 'react';

export function FeatureCardClient({ data }: { data: FeatureData }) {
  const [expanded, setExpanded] = useState(false);
  
  return (
    <button onClick={() => setExpanded(!expanded)}>
      {expanded ? data.details : 'Show more'}
    </button>
  );
}
```

## TypeScript Patterns

### Interface Naming

```tsx
// Component props: ComponentNameProps
interface MetricCardProps { ... }

// Data types: TypeName or SchemaName
interface DealerData { ... }
type AlertType = 'info' | 'warning' | 'error';
```

### Generic Components

```tsx
interface DataListProps<T> {
  items: T[];
  renderItem: (item: T) => React.ReactNode;
  className?: string;
  ref?: React.Ref<HTMLUListElement>;
}

export function DataList<T>({ items, renderItem, className, ref }: DataListProps<T>) {
  return (
    <ul ref={ref} className={className}>
      {items.map((item, index) => (
        <li key={index}>{renderItem(item)}</li>
      ))}
    </ul>
  );
}
```

## Converting Legacy Components

When encountering `forwardRef` in existing code or shadcn-admin reference:

1. Remove `forwardRef` wrapper
2. Add `ref?: React.Ref<ElementType>` to props interface
3. Destructure `ref` from props
4. Keep ref assignment unchanged

### Migration Example

```tsx
// Before (shadcn-admin pattern)
const Input = forwardRef<HTMLInputElement, InputProps>(
  ({ className, type, ...props }, ref) => {
    return <input type={type} className={className} ref={ref} {...props} />;
  }
);
Input.displayName = 'Input';

// After (React 19 pattern)
interface InputProps extends React.InputHTMLAttributes<HTMLInputElement> {
  ref?: React.Ref<HTMLInputElement>;
}

export function Input({ className, type, ref, ...props }: InputProps) {
  return <input type={type} className={className} ref={ref} {...props} />;
}
```

## Common Gotchas

1. **displayName not needed** — Named function exports don't need displayName
2. **No forwardRef import** — Remove `import { forwardRef } from 'react'`
3. **ref is optional** — Always type as `React.Ref<T>` not `React.RefObject<T>`
4. **Spread props carefully** — Ensure ref isn't in spread: `{ ref, ...rest }`
