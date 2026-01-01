---
name: styling-expert
description: "Use this skill when the user needs to style components, apply design tokens, work with Tailwind 4, customize themes, or implement responsive designs for Vandoko. Handles OKLCH color space, CSS custom properties, gradient effects, and dark mode. Triggers: styling, theme, colors, design tokens, Tailwind, CSS, gradient, dark mode, responsive, brand colors."
---

# Styling Expert

Handles styling, theming, and design token application for Vandoko.

## Quick Reference

### Brand Accent Colors

Located in `apps/marketing/src/app/globals.css`:

```css
/* Base tokens (defined in :root) */
--brand-accent-cyan: oklch(0.85 0.17 195);
--brand-accent-magenta: oklch(0.58 0.25 330);
--brand-accent-cyan-light: oklch(0.77 0.15 210);
--brand-accent-magenta-light: oklch(0.48 0.23 325);
--brand-accent-magenta-dark: oklch(0.40 0.20 340);
--brand-accent-blue: oklch(0.55 0.22 260);
--brand-accent-blue-mid: oklch(0.50 0.17 250);
--brand-accent-blue-light: oklch(0.56 0.15 235);

/* Tailwind 4 aliases (defined in @theme) */
--color-brand-accent-cyan: var(--brand-accent-cyan);
--color-brand-accent-magenta: var(--brand-accent-magenta);
/* ... etc */
```

**Usage:** Either naming convention works:
- Legacy: `var(--brand-accent-cyan)`
- Tailwind 4: `var(--color-brand-accent-cyan)`

### Usage in Components

```tsx
// Solid background
className="bg-[var(--color-brand-accent-cyan)]"

// Gradient
className="bg-gradient-to-r from-[var(--color-brand-accent-cyan)] to-[var(--color-brand-accent-magenta)]"

// Text with gradient
className="bg-gradient-to-r from-[var(--color-brand-accent-cyan)] via-[var(--color-brand-accent-magenta)] to-[var(--color-brand-accent-blue)] bg-clip-text text-transparent"
```

## Tailwind 4 Patterns

### @theme Directive

Tailwind 4 uses `@theme` for custom values:

```css
@import "tailwindcss";

@theme {
  --color-brand-cyan: oklch(0.85 0.15 195);
  --color-brand-magenta: oklch(0.65 0.25 330);
  --color-brand-blue: oklch(0.55 0.2 260);
  
  --font-display: "Cal Sans", system-ui, sans-serif;
  --font-body: "Inter", system-ui, sans-serif;
}
```

### Responsive Design (Mobile-First)

```tsx
// Mobile first approach
className="text-base md:text-lg lg:text-xl"
className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4"
className="px-4 md:px-6 lg:px-8"
className="py-8 md:py-12 lg:py-16"
```

### Container Queries

```tsx
// Container query parent
className="@container"

// Child responsive to container
className="@sm:flex @md:grid @lg:grid-cols-2"
```

## Semantic Token System

### When to Use Each Token

| Need | Token | Example |
|------|-------|---------|
| Page background | `bg-background` | Main content area |
| Card background | `bg-card` | Cards, dialogs |
| Muted areas | `bg-muted` | Subtle backgrounds |
| Primary text | `text-foreground` | Headings, body |
| Secondary text | `text-muted-foreground` | Labels, hints |
| Borders | `border-border` | Dividers, outlines |
| Focus rings | `ring-ring` | Focus states |
| Brand accent | `var(--color-brand-accent-*)` | CTAs, highlights |

### Dark Mode

Tokens automatically adapt. For manual dark mode styles:

```tsx
className="bg-white dark:bg-zinc-900"
className="text-zinc-900 dark:text-zinc-100"
```

## Common Patterns

### Hero Section

```tsx
<section className="relative overflow-hidden bg-background py-24 md:py-32">
  {/* Gradient orb */}
  <div className="absolute -top-40 -right-40 h-80 w-80 rounded-full bg-[var(--color-brand-accent-cyan)] opacity-20 blur-3xl" />
  <div className="absolute -bottom-40 -left-40 h-80 w-80 rounded-full bg-[var(--color-brand-accent-magenta)] opacity-20 blur-3xl" />
  
  <div className="container relative mx-auto px-4">
    <h1 className="text-4xl font-bold tracking-tight text-foreground md:text-6xl">
      <span className="bg-gradient-to-r from-[var(--color-brand-accent-cyan)] to-[var(--color-brand-accent-magenta)] bg-clip-text text-transparent">
        Headline
      </span>
    </h1>
  </div>
</section>
```

### Card with Hover

```tsx
<div className="group rounded-lg border border-border bg-card p-6 transition-all hover:border-[var(--color-brand-accent-cyan)] hover:shadow-lg hover:shadow-[var(--color-brand-accent-cyan)]/10">
  <h3 className="text-lg font-semibold text-card-foreground group-hover:text-[var(--color-brand-accent-cyan)]">
    Title
  </h3>
</div>
```

### Animated Gradient Border

```tsx
<div className="relative rounded-lg p-[1px]">
  <div className="absolute inset-0 rounded-lg bg-gradient-to-r from-[var(--color-brand-accent-cyan)] via-[var(--color-brand-accent-magenta)] to-[var(--color-brand-accent-blue)] opacity-75" />
  <div className="relative rounded-lg bg-card p-6">
    Content
  </div>
</div>
```

### Glass Effect

```tsx
<div className="rounded-lg border border-white/10 bg-white/5 p-6 backdrop-blur-lg">
  Content
</div>
```

## Source Files

| App | Location | Purpose |
|-----|----------|---------|
| Marketing | `apps/marketing/src/app/globals.css` | Marketing theme |
| Dashboard | `apps/dashboard/src/app/globals.css` | Dashboard theme |
| Shared | `packages/ui/src/globals.css` | Shared tokens |

## Workflow

### 1. Identify Styling Need

- New component styling → Apply tokens directly
- Theme modification → Edit globals.css
- Brand color usage → Use `var(--color-brand-accent-*)`
- Responsive layout → Mobile-first breakpoints

### 2. Apply Tokens

Never use hard-coded colors. Always use:
- Semantic tokens: `bg-background`, `text-foreground`
- Brand tokens: `var(--color-brand-accent-cyan)`

### 3. Verify

```bash
# Check for hard-coded colors
grep -r "#[0-9a-fA-F]\{3,6\}" <file-path>

# Check for Tailwind palette usage
grep -r "bg-gray-\|text-blue-" <file-path>
```

## Anti-Patterns

❌ **Never:**
```tsx
className="bg-[#00e5ff]"          // Hard-coded hex
className="text-gray-500"          // Tailwind palette
style={{ color: 'rgb(0,0,0)' }}   // Inline styles
```

✅ **Always:**
```tsx
className="bg-[var(--color-brand-accent-cyan)]"
className="text-muted-foreground"
className="bg-primary text-primary-foreground"
```

---

**Styling Expert Skill v1.0** | December 2025
