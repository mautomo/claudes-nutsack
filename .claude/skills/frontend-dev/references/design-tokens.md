# Vandoko Design Tokens

## Color System (OKLCH)

OKLCH provides perceptually uniform colors. Format: `oklch(lightness chroma hue)`

### Brand Accents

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

/* Tailwind 4 aliases (defined in @theme) - use either convention */
--color-brand-accent-cyan: var(--brand-accent-cyan);
--color-brand-accent-magenta: var(--brand-accent-magenta);
/* ... etc */
```

### Semantic Colors (shadcn/ui compatible)

```css
/* Light mode */
--background: oklch(1 0 0);
--foreground: oklch(0.145 0 0);
--card: oklch(1 0 0);
--card-foreground: oklch(0.145 0 0);
--popover: oklch(1 0 0);
--popover-foreground: oklch(0.145 0 0);
--primary: oklch(0.205 0 0);
--primary-foreground: oklch(0.985 0 0);
--secondary: oklch(0.965 0 0);
--secondary-foreground: oklch(0.205 0 0);
--muted: oklch(0.965 0 0);
--muted-foreground: oklch(0.556 0 0);
--accent: oklch(0.965 0 0);
--accent-foreground: oklch(0.205 0 0);
--destructive: oklch(0.577 0.245 27.325);
--destructive-foreground: oklch(0.577 0.245 27.325);
--border: oklch(0.922 0 0);
--input: oklch(0.922 0 0);
--ring: oklch(0.708 0 0);

/* Dark mode (.dark) */
--background: oklch(0.145 0 0);
--foreground: oklch(0.985 0 0);
--card: oklch(0.145 0 0);
--card-foreground: oklch(0.985 0 0);
--popover: oklch(0.145 0 0);
--popover-foreground: oklch(0.985 0 0);
--primary: oklch(0.985 0 0);
--primary-foreground: oklch(0.205 0 0);
--secondary: oklch(0.269 0 0);
--secondary-foreground: oklch(0.985 0 0);
--muted: oklch(0.269 0 0);
--muted-foreground: oklch(0.708 0 0);
--accent: oklch(0.269 0 0);
--accent-foreground: oklch(0.985 0 0);
--destructive: oklch(0.396 0.141 25.723);
--destructive-foreground: oklch(0.985 0 0);
--border: oklch(0.269 0 0);
--input: oklch(0.269 0 0);
--ring: oklch(0.439 0 0);
```

### Dashboard Sidebar Tokens

```css
--sidebar-background: oklch(0.985 0 0);
--sidebar-foreground: oklch(0.556 0 0);
--sidebar-primary: oklch(0.205 0 0);
--sidebar-primary-foreground: oklch(0.985 0 0);
--sidebar-accent: oklch(0.965 0 0);
--sidebar-accent-foreground: oklch(0.205 0 0);
--sidebar-border: oklch(0.922 0 0);
--sidebar-ring: oklch(0.708 0 0);

/* Dark mode */
.dark {
  --sidebar-background: oklch(0.205 0 0);
  --sidebar-foreground: oklch(0.708 0 0);
  --sidebar-primary: oklch(0.488 0.243 264.376);
  --sidebar-primary-foreground: oklch(0.985 0 0);
  --sidebar-accent: oklch(0.269 0 0);
  --sidebar-accent-foreground: oklch(0.985 0 0);
  --sidebar-border: oklch(0.269 0 0);
  --sidebar-ring: oklch(0.439 0 0);
}
```

## Usage in Tailwind 4

### Direct Token Usage

```tsx
// Background colors
<div className="bg-background" />
<div className="bg-card" />
<div className="bg-[var(--color-brand-accent-cyan)]" />

// Text colors
<p className="text-foreground" />
<p className="text-muted-foreground" />

// Borders
<div className="border-border" />
<div className="ring-ring" />
```

### Brand Gradients

```tsx
// Cyan to Magenta gradient
<div className="bg-gradient-to-r from-[var(--color-brand-accent-cyan)] to-[var(--color-brand-accent-magenta)]" />

// Blue to Cyan gradient
<div className="bg-gradient-to-br from-[var(--color-brand-accent-blue)] to-[var(--color-brand-accent-cyan)]" />

// Animated gradient text
<span className="bg-gradient-to-r from-[var(--color-brand-accent-cyan)] via-[var(--color-brand-accent-magenta)] to-[var(--color-brand-accent-blue)] bg-clip-text text-transparent" />
```

### Chart Colors

```css
--chart-1: oklch(0.646 0.222 41.116);
--chart-2: oklch(0.6 0.118 184.704);
--chart-3: oklch(0.398 0.07 227.392);
--chart-4: oklch(0.828 0.189 84.429);
--chart-5: oklch(0.769 0.188 70.08);
```

## Source Files

| App | Token Location |
|-----|----------------|
| Marketing | `apps/marketing/src/app/globals.css` |
| Dashboard | `apps/dashboard/src/app/globals.css` |
| Shared UI | `packages/ui/src/globals.css` |

## Converting HSL to OKLCH

When adapting shadcn-admin or other HSL-based code:

```
HSL → OKLCH Conversion Guide:
hsl(0 0% 100%)     → oklch(1 0 0)        /* white */
hsl(0 0% 0%)       → oklch(0 0 0)        /* black */
hsl(222 47% 11%)   → oklch(0.205 0 0)    /* near-black */
hsl(0 84% 60%)     → oklch(0.577 0.245 27.325)  /* red */
```

Use browser devtools or https://oklch.com for precise conversions.

## Anti-Patterns

❌ **Never use:**
```tsx
// Hard-coded colors
<div className="bg-[#00e5ff]" />
<div className="text-gray-500" />
<div style={{ color: 'rgb(0, 229, 255)' }} />
```

✅ **Always use:**
```tsx
// Design tokens - either naming convention works
<div className="bg-[var(--brand-accent-cyan)]" />
<div className="bg-[var(--color-brand-accent-cyan)]" />
<div className="text-muted-foreground" />
<div className="bg-primary text-primary-foreground" />
```
