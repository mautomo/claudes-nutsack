---
name: testing-specialist
description: "Use this skill when the user needs to write tests for Vandoko components. Creates component tests using React Testing Library and Vitest. Applies testing best practices: test behavior not implementation, accessible queries, userEvent for interactions. Triggers: test, testing, write test, component test, unit test, integration test, vitest."
---

# Testing Specialist

Creates component tests following Vandoko testing patterns.

## Quick Reference

| Test Type | Tool | Use Case |
|-----------|------|----------|
| Component unit | React Testing Library + Vitest | Isolated component behavior |
| Integration | React Testing Library | Component interactions |
| E2E | Playwright | Full user flows |

## Philosophy

1. **Test behavior, not implementation** — what users see/do, not internal state
2. **Accessible queries first** — `getByRole`, `getByLabelText` over `getByTestId`
3. **User-centric interactions** — `userEvent` over `fireEvent`
4. **Arrange-Act-Assert** — clear test structure

## Test File Structure

```
components/
├── metric-card.tsx
├── metric-card.test.tsx    # Co-located test file
```

## Basic Test Template

```tsx
import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { describe, it, expect, vi } from 'vitest';
import { MetricCard } from './metric-card';

describe('MetricCard', () => {
  it('renders title and value', () => {
    render(<MetricCard title="Revenue" value="$50,000" />);

    expect(screen.getByText('Revenue')).toBeInTheDocument();
    expect(screen.getByText('$50,000')).toBeInTheDocument();
  });

  it('displays positive trend indicator', () => {
    render(<MetricCard title="Sales" value="150" change={12} trend="up" />);

    expect(screen.getByText('+12%')).toBeInTheDocument();
  });
});
```

## Query Priority

Use queries in this order (most to least preferred):

### 1. Accessible Queries (Preferred)

```tsx
// By role (buttons, headings, links)
screen.getByRole('button', { name: /submit/i });
screen.getByRole('heading', { level: 1 });
screen.getByRole('link', { name: /learn more/i });

// By label (form inputs)
screen.getByLabelText(/email address/i);
screen.getByLabelText(/password/i);

// By placeholder (when label unavailable)
screen.getByPlaceholderText(/search/i);

// By text content
screen.getByText(/welcome back/i);
```

### 2. Semantic Queries

```tsx
// By alt text (images)
screen.getByAltText(/company logo/i);

// By title attribute
screen.getByTitle(/close modal/i);

// By display value (inputs)
screen.getByDisplayValue(/john@example.com/i);
```

### 3. Test IDs (Last Resort)

```tsx
// Only when no accessible query works
screen.getByTestId('custom-chart');
```

## User Interactions

Always use `userEvent` with async/await:

```tsx
import userEvent from '@testing-library/user-event';

it('handles button click', async () => {
  const user = userEvent.setup();
  const handleClick = vi.fn();

  render(<Button onClick={handleClick}>Click me</Button>);

  await user.click(screen.getByRole('button', { name: /click me/i }));

  expect(handleClick).toHaveBeenCalledTimes(1);
});
```

### Common Interactions

```tsx
// Click
await user.click(element);

// Double click
await user.dblClick(element);

// Type text
await user.type(input, 'Hello world');

// Clear and type
await user.clear(input);
await user.type(input, 'New text');

// Select option
await user.selectOptions(select, 'option-value');

// Tab navigation
await user.tab();

// Keyboard
await user.keyboard('{Enter}');
await user.keyboard('{Escape}');

// Hover
await user.hover(element);
await user.unhover(element);
```

## Testing Patterns

### Form Submission

```tsx
it('submits form with user data', async () => {
  const user = userEvent.setup();
  const handleSubmit = vi.fn();

  render(<ContactForm onSubmit={handleSubmit} />);

  await user.type(screen.getByLabelText(/name/i), 'John Doe');
  await user.type(screen.getByLabelText(/email/i), 'john@example.com');
  await user.type(screen.getByLabelText(/message/i), 'Hello there');

  await user.click(screen.getByRole('button', { name: /send/i }));

  expect(handleSubmit).toHaveBeenCalledWith({
    name: 'John Doe',
    email: 'john@example.com',
    message: 'Hello there',
  });
});
```

### Async Content

```tsx
it('loads and displays data', async () => {
  render(<DataWidget />);

  // Initially shows loading
  expect(screen.getByText(/loading/i)).toBeInTheDocument();

  // Wait for data to appear
  const data = await screen.findByText(/market analysis/i);
  expect(data).toBeInTheDocument();

  // Loading should be gone
  expect(screen.queryByText(/loading/i)).not.toBeInTheDocument();
});
```

### Error States

```tsx
it('displays validation errors', async () => {
  const user = userEvent.setup();

  render(<SignupForm />);

  // Submit empty form
  await user.click(screen.getByRole('button', { name: /sign up/i }));

  // Check for error messages
  expect(await screen.findByText(/email is required/i)).toBeInTheDocument();
  expect(screen.getByText(/password is required/i)).toBeInTheDocument();
});
```

### Conditional Rendering

```tsx
it('toggles content visibility', async () => {
  const user = userEvent.setup();

  render(<Accordion title="Details" content="Hidden content" />);

  // Content initially hidden
  expect(screen.queryByText(/hidden content/i)).not.toBeInTheDocument();

  // Click to expand
  await user.click(screen.getByRole('button', { name: /details/i }));

  // Content now visible
  expect(screen.getByText(/hidden content/i)).toBeInTheDocument();
});
```

### Modal/Dialog

```tsx
it('opens and closes modal', async () => {
  const user = userEvent.setup();

  render(<ConfirmDialog />);

  // Open modal
  await user.click(screen.getByRole('button', { name: /delete/i }));

  // Modal appears
  expect(screen.getByRole('dialog')).toBeInTheDocument();
  expect(screen.getByText(/are you sure/i)).toBeInTheDocument();

  // Close modal
  await user.click(screen.getByRole('button', { name: /cancel/i }));

  // Modal gone
  expect(screen.queryByRole('dialog')).not.toBeInTheDocument();
});
```

## Mocking

### Mock Functions

```tsx
import { vi } from 'vitest';

const mockFn = vi.fn();
const mockFnWithReturn = vi.fn().mockReturnValue('value');
const mockAsyncFn = vi.fn().mockResolvedValue({ data: 'result' });
```

### Mock Modules

```tsx
// At top of test file
vi.mock('@/lib/api', () => ({
  fetchDealers: vi.fn().mockResolvedValue([
    { id: '1', name: 'Dealer A' },
    { id: '2', name: 'Dealer B' },
  ]),
}));
```

### Mock Next.js Router

```tsx
import { useRouter } from 'next/navigation';

vi.mock('next/navigation', () => ({
  useRouter: vi.fn(),
  usePathname: vi.fn().mockReturnValue('/dashboard'),
}));

it('navigates on click', async () => {
  const push = vi.fn();
  (useRouter as vi.Mock).mockReturnValue({ push });

  const user = userEvent.setup();
  render(<NavLink href="/settings">Settings</NavLink>);

  await user.click(screen.getByRole('link', { name: /settings/i }));

  expect(push).toHaveBeenCalledWith('/settings');
});
```

## Testing Custom Hooks

```tsx
import { renderHook, act } from '@testing-library/react';
import { useCounter } from './use-counter';

describe('useCounter', () => {
  it('increments count', () => {
    const { result } = renderHook(() => useCounter());

    expect(result.current.count).toBe(0);

    act(() => {
      result.current.increment();
    });

    expect(result.current.count).toBe(1);
  });
});
```

## Test Organization

```tsx
describe('ComponentName', () => {
  // Group by feature or behavior
  describe('rendering', () => {
    it('renders with default props', () => {});
    it('renders with custom className', () => {});
  });

  describe('interactions', () => {
    it('handles click', async () => {});
    it('handles keyboard navigation', async () => {});
  });

  describe('edge cases', () => {
    it('handles empty data', () => {});
    it('handles error state', () => {});
  });
});
```

## Running Tests

```bash
# Run all tests
pnpm test

# Run tests in watch mode
pnpm test --watch

# Run specific test file
pnpm test metric-card.test.tsx

# Run with coverage
pnpm test --coverage

# Run tests matching pattern
pnpm test -t "handles click"
```

## Anti-Patterns

❌ **Never:**
```tsx
// Test implementation details
expect(component.state.isOpen).toBe(true);

// Use fireEvent when userEvent available
fireEvent.click(button);

// Query by class or structure
container.querySelector('.btn-primary');

// Test snapshot without purpose
expect(component).toMatchSnapshot();
```

✅ **Always:**
```tsx
// Test user-visible behavior
expect(screen.getByText(/details/i)).toBeVisible();

// Use userEvent for interactions
await user.click(button);

// Query by role/accessible name
screen.getByRole('button', { name: /submit/i });

// Snapshot for complex static output only
expect(serializedData).toMatchSnapshot();
```

## Checklist

```
- [ ] Test file co-located with component
- [ ] Tests describe behavior, not implementation
- [ ] Accessible queries used (getByRole, getByLabelText)
- [ ] userEvent with async/await for interactions
- [ ] Edge cases covered (empty, error, loading)
- [ ] Mocks properly scoped and cleaned up
- [ ] Tests pass independently (no order dependency)
- [ ] Descriptive test names
```

---

**Testing Specialist Skill v1.0** | December 2025
