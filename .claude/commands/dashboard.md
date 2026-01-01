# /dashboard - shadcn-admin Integration

Integrate shadcn-admin-1.0.0 components into the dashboard app with proper token mapping.

## Usage
```
/dashboard integrate <component-name>
/dashboard list
/dashboard audit
```

## Tools

### Core Tools
- `Read` - Extract patterns from shadcn-admin source
- `Write`, `Edit` - Generate adapted components
- `Glob`, `Grep` - Find components and dependencies
- `Task` - Delegate to frontend sub-agents

### MCP Tools

**shadcn MCP** - Component scaffolding:
- `add <component>` - Add base shadcn/ui components
- `diff <component>` - Check for updates
- List available primitives

**Supabase MCP** - Type generation:
- Regenerate database types after schema integration
- Verify RLS for dashboard data access

**Vercel MCP** - Deployment verification:
- Preview deployments for visual QA
- Check build status after integration

## Source Reference

Components sourced from `/shadcn-admin-1.0.0` (gitignored reference template):
```
shadcn-admin-1.0.0/
├── src/
│   ├── components/     # Pre-built admin components
│   ├── features/       # Feature modules (auth, dashboard, etc.)
│   ├── hooks/          # Shared hooks
│   ├── lib/            # Utilities
│   └── routes/         # Page routes (reference only)
└── public/             # Static assets
```

## Integration Strategy

### 1. Component Extraction
Extract from shadcn-admin → adapt to Vandoko patterns:

| shadcn-admin | Target Location | Adaptation |
|--------------|-----------------|------------|
| `components/` | `packages/ui/` | Strip theming, use Vandoko tokens |
| `features/` | `apps/dashboard/src/features/` | Keep structure, update imports |
| `hooks/` | `packages/ui/hooks/` | Generalize for reuse |

### 2. Token Mapping

shadcn-admin uses HSL → Vandoko uses OKLCH:

```css
/* shadcn-admin (HSL) */
--primary: 222.2 47.4% 11.2%;

/* Vandoko (OKLCH) */
--primary: oklch(0.205 0.027 264.376);
```

Mapping script in `/packages/config/scripts/token-mapper.ts`

### 3. React 19 Adaptations

shadcn-admin may use:
- `forwardRef` → Convert to `ref` prop
- Class components → Convert to functional
- `useEffect` for data → Consider Server Components

## Context Window Strategy

Integration uses **reference-only reads**:

1. **Catalog scan** (~300 tokens)
   - List available components
   - Extract export signatures

2. **Pattern extraction** (~500 tokens)
   - Read target component
   - Identify patterns, not full implementation

3. **Adaptation generation** (~800 tokens)
   - Generate adapted version
   - Apply Vandoko conventions

**Never load full shadcn-admin into context** - extract patterns incrementally.

## Commands

### `/dashboard integrate sidebar`
```
Integrating: Sidebar component
─────────────────────────────
Source: shadcn-admin-1.0.0/src/components/sidebar.tsx
Target: packages/ui/src/components/sidebar/

Steps:
1. Extract component structure (skip implementation)
2. Identify dependencies (icons, hooks, utils)
3. Generate adapted version with Vandoko tokens
4. Create barrel export

Output:
├─ packages/ui/src/components/sidebar/sidebar.tsx
├─ packages/ui/src/components/sidebar/sidebar-nav.tsx
├─ packages/ui/src/components/sidebar/index.ts
└─ apps/dashboard/src/components/layout/app-sidebar.tsx
```

### `/dashboard list`
```
Available shadcn-admin Components
─────────────────────────────────
Layout:
  ├─ sidebar          Not integrated
  ├─ header           Not integrated
  └─ app-shell        Not integrated

Data Display:
  ├─ data-table       Not integrated
  ├─ stats-card       Not integrated
  └─ chart-wrapper    Not integrated

Forms:
  ├─ search-form      Not integrated
  └─ filter-form      Not integrated
```

### `/dashboard audit`
```
Integration Audit
─────────────────
Integrated: 0/12 components
Token compatibility: Not verified
React 19 issues: Unknown

Run full audit? (requires ~2000 tokens)
```

## Integration Checklist

Per component:
- [ ] Extract structure (not full source)
- [ ] Map HSL tokens to OKLCH
- [ ] Remove forwardRef, use ref prop
- [ ] Update imports to Vandoko paths
- [ ] Add to packages/ui barrel export
- [ ] Create dashboard-specific wrapper if needed
- [ ] Verify accessibility
