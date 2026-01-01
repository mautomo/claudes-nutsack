# Component Templates

Reusable patterns for Vandoko components. Copy and adapt as needed.

## Basic Component

```tsx
import { cn } from '@/lib/utils';

interface ComponentNameProps {
  className?: string;
  children?: React.ReactNode;
  ref?: React.Ref<HTMLDivElement>;
}

export function ComponentName({ className, children, ref }: ComponentNameProps) {
  return (
    <div ref={ref} className={cn('', className)}>
      {children}
    </div>
  );
}
```

## Interactive Component (Client)

```tsx
'use client';

import { useState } from 'react';
import { cn } from '@/lib/utils';

interface ToggleCardProps {
  title: string;
  content: string;
  className?: string;
  ref?: React.Ref<HTMLDivElement>;
}

export function ToggleCard({ title, content, className, ref }: ToggleCardProps) {
  const [isExpanded, setIsExpanded] = useState(false);

  return (
    <div
      ref={ref}
      className={cn(
        'rounded-lg border bg-card p-4 transition-all',
        isExpanded && 'ring-2 ring-ring',
        className
      )}
    >
      <button
        onClick={() => setIsExpanded(!isExpanded)}
        className="flex w-full items-center justify-between text-left"
      >
        <span className="font-medium text-card-foreground">{title}</span>
        <span className="text-muted-foreground">
          {isExpanded ? '−' : '+'}
        </span>
      </button>
      {isExpanded && (
        <p className="mt-2 text-sm text-muted-foreground">{content}</p>
      )}
    </div>
  );
}
```

## Data Display Component

```tsx
import { cn } from '@/lib/utils';
import { Badge } from '@/components/ui/badge';

interface MetricCardProps {
  title: string;
  value: string | number;
  change?: number;
  trend?: 'up' | 'down' | 'neutral';
  className?: string;
  ref?: React.Ref<HTMLDivElement>;
}

export function MetricCard({
  title,
  value,
  change,
  trend = 'neutral',
  className,
  ref,
}: MetricCardProps) {
  const trendColors = {
    up: 'text-green-600 dark:text-green-400',
    down: 'text-red-600 dark:text-red-400',
    neutral: 'text-muted-foreground',
  };

  return (
    <div
      ref={ref}
      className={cn(
        'rounded-lg border bg-card p-6',
        className
      )}
    >
      <p className="text-sm font-medium text-muted-foreground">{title}</p>
      <div className="mt-2 flex items-baseline gap-2">
        <span className="text-3xl font-bold text-card-foreground">{value}</span>
        {change !== undefined && (
          <Badge variant="secondary" className={trendColors[trend]}>
            {change > 0 ? '+' : ''}{change}%
          </Badge>
        )}
      </div>
    </div>
  );
}
```

## List Component with Generic Type

```tsx
import { cn } from '@/lib/utils';

interface DataListProps<T> {
  items: T[];
  renderItem: (item: T, index: number) => React.ReactNode;
  keyExtractor: (item: T, index: number) => string;
  emptyMessage?: string;
  className?: string;
  ref?: React.Ref<HTMLUListElement>;
}

export function DataList<T>({
  items,
  renderItem,
  keyExtractor,
  emptyMessage = 'No items',
  className,
  ref,
}: DataListProps<T>) {
  if (items.length === 0) {
    return (
      <p className="py-8 text-center text-muted-foreground">{emptyMessage}</p>
    );
  }

  return (
    <ul ref={ref} className={cn('space-y-2', className)}>
      {items.map((item, index) => (
        <li key={keyExtractor(item, index)}>{renderItem(item, index)}</li>
      ))}
    </ul>
  );
}
```

## Form Input Component

```tsx
'use client';

import { cn } from '@/lib/utils';
import { Label } from '@/components/ui/label';
import { Input } from '@/components/ui/input';

interface FormFieldProps {
  id: string;
  label: string;
  type?: string;
  placeholder?: string;
  error?: string;
  required?: boolean;
  className?: string;
  ref?: React.Ref<HTMLInputElement>;
}

export function FormField({
  id,
  label,
  type = 'text',
  placeholder,
  error,
  required,
  className,
  ref,
}: FormFieldProps) {
  return (
    <div className={cn('space-y-2', className)}>
      <Label htmlFor={id}>
        {label}
        {required && <span className="text-destructive"> *</span>}
      </Label>
      <Input
        ref={ref}
        id={id}
        type={type}
        placeholder={placeholder}
        aria-invalid={!!error}
        aria-describedby={error ? `${id}-error` : undefined}
        className={cn(error && 'border-destructive')}
      />
      {error && (
        <p id={`${id}-error`} className="text-sm text-destructive">
          {error}
        </p>
      )}
    </div>
  );
}
```

## Dashboard Widget (Server + Client Hybrid)

```tsx
// widget-container.tsx (Server Component)
import { Suspense } from 'react';
import { cn } from '@/lib/utils';
import { Skeleton } from '@/components/ui/skeleton';
import { WidgetContent } from './widget-content';

interface WidgetContainerProps {
  title: string;
  dataPromise: Promise<unknown>;
  className?: string;
}

export function WidgetContainer({
  title,
  dataPromise,
  className,
}: WidgetContainerProps) {
  return (
    <div className={cn('rounded-lg border bg-card', className)}>
      <div className="border-b px-4 py-3">
        <h3 className="font-semibold text-card-foreground">{title}</h3>
      </div>
      <Suspense fallback={<WidgetSkeleton />}>
        <WidgetContent dataPromise={dataPromise} />
      </Suspense>
    </div>
  );
}

function WidgetSkeleton() {
  return (
    <div className="p-4 space-y-2">
      <Skeleton className="h-4 w-3/4" />
      <Skeleton className="h-4 w-1/2" />
      <Skeleton className="h-4 w-5/6" />
    </div>
  );
}
```

```tsx
// widget-content.tsx (Client Component)
'use client';

import { use } from 'react';

interface WidgetContentProps {
  dataPromise: Promise<unknown>;
}

export function WidgetContent({ dataPromise }: WidgetContentProps) {
  const data = use(dataPromise);
  
  return (
    <div className="p-4">
      {/* Render data */}
    </div>
  );
}
```

## Marketing Section Component

```tsx
import { cn } from '@/lib/utils';

interface SectionProps {
  title: string;
  subtitle?: string;
  children: React.ReactNode;
  className?: string;
  ref?: React.Ref<HTMLElement>;
}

export function Section({
  title,
  subtitle,
  children,
  className,
  ref,
}: SectionProps) {
  return (
    <section
      ref={ref}
      className={cn('py-16 md:py-24', className)}
    >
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

## File Naming Convention

| Component | File Name | Export Name |
|-----------|-----------|-------------|
| MetricCard | `metric-card.tsx` | `MetricCard` |
| DataList | `data-list.tsx` | `DataList` |
| FormField | `form-field.tsx` | `FormField` |
| AIInsights | `ai-insights.tsx` | `AIInsights` |

## Directory Structure

```
components/
├── ui/                 # shadcn/ui base components
├── widgets/            # Dashboard widgets
├── sections/           # Marketing page sections
├── layout/             # Navigation, footer, sidebar
├── market-intelligence/# Domain-specific components
└── forms/              # Form components
```
