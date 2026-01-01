---
name: animation-specialist
description: "Use this skill when the user needs animations, transitions, or motion effects for Vandoko components. Implements Framer Motion patterns, CSS transitions, micro-interactions, and scroll-triggered animations. Respects reduced-motion preferences. Triggers: animation, animate, motion, transition, hover effect, scroll animation, micro-interaction, Framer Motion."
---

# Animation Specialist

Adds smooth, purposeful animations following Vandoko motion patterns.

## Quick Reference

| Animation Type | Approach | When to Use |
|----------------|----------|-------------|
| Hover/focus states | CSS `transition-*` | Simple state changes |
| Enter/exit | Framer Motion | Component mount/unmount |
| Scroll-triggered | Framer Motion + viewport | Reveal on scroll |
| Gestures | Framer Motion | Drag, tap, hover effects |
| Staggered lists | Framer Motion variants | Sequential reveals |

## Principles

1. **Purposeful motion** — animations should guide, not distract
2. **Subtle durations** — 150-400ms for most UI
3. **Respect preferences** — honor `prefers-reduced-motion`
4. **GPU-accelerated** — animate `opacity`, `transform` (not `width`, `height`)

## Framer Motion Patterns

**All Framer Motion components require `'use client'`**

### Fade In

```tsx
'use client';

import { motion } from 'framer-motion';

export function FadeIn({ children }: { children: React.ReactNode }) {
  return (
    <motion.div
      initial={{ opacity: 0 }}
      animate={{ opacity: 1 }}
      transition={{ duration: 0.3 }}
    >
      {children}
    </motion.div>
  );
}
```

### Slide Up on Enter

```tsx
'use client';

import { motion } from 'framer-motion';

export function SlideUp({ children }: { children: React.ReactNode }) {
  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.4, ease: 'easeOut' }}
    >
      {children}
    </motion.div>
  );
}
```

### Scroll-Triggered Reveal

```tsx
'use client';

import { motion } from 'framer-motion';

export function RevealOnScroll({ children }: { children: React.ReactNode }) {
  return (
    <motion.div
      initial={{ opacity: 0, y: 40 }}
      whileInView={{ opacity: 1, y: 0 }}
      viewport={{ once: true, margin: '-100px' }}
      transition={{ duration: 0.5, ease: 'easeOut' }}
    >
      {children}
    </motion.div>
  );
}
```

### Staggered Children

```tsx
'use client';

import { motion } from 'framer-motion';

const containerVariants = {
  hidden: { opacity: 0 },
  visible: {
    opacity: 1,
    transition: {
      staggerChildren: 0.1,
      delayChildren: 0.2,
    },
  },
};

const itemVariants = {
  hidden: { opacity: 0, y: 20 },
  visible: { opacity: 1, y: 0 },
};

interface StaggeredListProps {
  items: Array<{ id: string; content: React.ReactNode }>;
}

export function StaggeredList({ items }: StaggeredListProps) {
  return (
    <motion.ul
      variants={containerVariants}
      initial="hidden"
      animate="visible"
      className="space-y-4"
    >
      {items.map((item) => (
        <motion.li key={item.id} variants={itemVariants}>
          {item.content}
        </motion.li>
      ))}
    </motion.ul>
  );
}
```

### Hover Scale Effect

```tsx
'use client';

import { motion } from 'framer-motion';

export function HoverCard({ children }: { children: React.ReactNode }) {
  return (
    <motion.div
      whileHover={{ scale: 1.02 }}
      whileTap={{ scale: 0.98 }}
      transition={{ type: 'spring', stiffness: 400, damping: 17 }}
      className="rounded-lg border bg-card p-6"
    >
      {children}
    </motion.div>
  );
}
```

### AnimatePresence (Exit Animations)

```tsx
'use client';

import { AnimatePresence, motion } from 'framer-motion';

interface ModalProps {
  isOpen: boolean;
  onClose: () => void;
  children: React.ReactNode;
}

export function AnimatedModal({ isOpen, onClose, children }: ModalProps) {
  return (
    <AnimatePresence>
      {isOpen && (
        <>
          {/* Backdrop */}
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            exit={{ opacity: 0 }}
            onClick={onClose}
            className="fixed inset-0 bg-black/50 z-40"
          />
          {/* Modal */}
          <motion.div
            initial={{ opacity: 0, scale: 0.95, y: 20 }}
            animate={{ opacity: 1, scale: 1, y: 0 }}
            exit={{ opacity: 0, scale: 0.95, y: 20 }}
            transition={{ type: 'spring', damping: 25, stiffness: 300 }}
            className="fixed inset-x-4 top-1/4 z-50 mx-auto max-w-lg rounded-lg bg-card p-6 shadow-xl"
          >
            {children}
          </motion.div>
        </>
      )}
    </AnimatePresence>
  );
}
```

## CSS Transitions (No JS Required)

For simple hover/focus states, prefer CSS:

```tsx
// Hover color change
className="transition-colors hover:bg-accent"

// Hover scale
className="transition-transform hover:scale-105"

// Multiple properties
className="transition-all duration-300 ease-in-out hover:shadow-lg hover:border-primary"

// Smooth opacity
className="transition-opacity duration-200 hover:opacity-80"
```

### Transition Utilities

| Class | Duration | Use Case |
|-------|----------|----------|
| `transition-colors` | 150ms | Background, text color changes |
| `transition-opacity` | 150ms | Fade effects |
| `transition-transform` | 150ms | Scale, translate, rotate |
| `transition-all` | 150ms | Multiple properties |
| `duration-200` | 200ms | Slightly slower |
| `duration-300` | 300ms | Noticeable transitions |

## Reduced Motion Support

Always respect user preferences:

### With Framer Motion

```tsx
'use client';

import { motion, useReducedMotion } from 'framer-motion';

export function AccessibleAnimation({ children }: { children: React.ReactNode }) {
  const shouldReduceMotion = useReducedMotion();

  return (
    <motion.div
      initial={{ opacity: 0, y: shouldReduceMotion ? 0 : 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: shouldReduceMotion ? 0 : 0.4 }}
    >
      {children}
    </motion.div>
  );
}
```

### With CSS

```css
@media (prefers-reduced-motion: reduce) {
  *,
  *::before,
  *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
  }
}
```

## Common Easing Functions

| Easing | Effect | Use Case |
|--------|--------|----------|
| `easeOut` | Fast start, slow end | Entering elements |
| `easeIn` | Slow start, fast end | Exiting elements |
| `easeInOut` | Smooth both ends | Looping animations |
| `spring` | Bouncy, natural | Interactive elements |

### Spring Configuration

```tsx
// Snappy (buttons, toggles)
transition={{ type: 'spring', stiffness: 400, damping: 17 }}

// Smooth (modals, cards)
transition={{ type: 'spring', stiffness: 300, damping: 25 }}

// Bouncy (playful UI)
transition={{ type: 'spring', stiffness: 500, damping: 15 }}
```

## Duration Guidelines

| Duration | Use Case |
|----------|----------|
| 100-150ms | Micro-interactions (button press) |
| 200-300ms | Standard transitions (hover, focus) |
| 300-400ms | Component enter/exit |
| 400-600ms | Page transitions, large reveals |
| 600ms+ | Hero animations, dramatic effects |

## Anti-Patterns

❌ **Never:**
```tsx
// Animate layout properties (causes reflow)
animate={{ width: '100%', height: 200 }}

// Excessively long durations
transition={{ duration: 2 }}

// Ignore reduced motion
// (no useReducedMotion check)
```

✅ **Always:**
```tsx
// Animate transform/opacity (GPU accelerated)
animate={{ scale: 1.1, opacity: 1 }}

// Reasonable durations
transition={{ duration: 0.3 }}

// Respect preferences
const shouldReduceMotion = useReducedMotion();
```

## Workflow

1. **Determine animation type** (enter, exit, hover, scroll)
2. **Choose approach** (CSS transition vs Framer Motion)
3. **Set duration** (150-400ms for most UI)
4. **Add reduced motion support**
5. **Test performance** (check for jank)

## Checklist

```
- [ ] Animation has clear purpose
- [ ] Duration is appropriate (150-400ms)
- [ ] GPU-accelerated properties used (opacity, transform)
- [ ] Reduced motion respected (useReducedMotion or CSS)
- [ ] 'use client' added for Framer Motion
- [ ] Spring config tuned for feel
- [ ] No layout thrashing (width/height animations)
```

---

**Animation Specialist Skill v1.0** | December 2025
