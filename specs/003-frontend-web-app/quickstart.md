# Quickstart: Frontend Web Application

**Feature Branch**: `003-frontend-web-app`
**Date**: 2026-01-16
**Prerequisites**: Backend API running (spec 002-backend-api)

## Development Setup

### 1. Install Dependencies

```bash
cd src/frontend
npm install
```

### 2. Configure Environment

Create `.env.local` from the example:

```bash
cp .env.example .env.local
```

Required environment variables:

```env
# Backend API URL
NEXT_PUBLIC_API_URL=http://localhost:8000

# Better Auth configuration
BETTER_AUTH_SECRET=your-secret-key-min-32-chars
BETTER_AUTH_URL=http://localhost:3000
```

### 3. Start Development Server

```bash
npm run dev
```

The application will be available at `http://localhost:3000`.

---

## Project Structure

```
src/frontend/
├── app/                    # Next.js App Router
│   ├── (auth)/             # Public auth pages
│   │   ├── login/
│   │   │   └── page.tsx
│   │   └── layout.tsx
│   ├── (app)/              # Protected app pages
│   │   ├── layout.tsx      # Main layout with header
│   │   └── page.tsx        # Task list (main page)
│   ├── layout.tsx          # Root layout
│   ├── globals.css         # Global styles
│   └── error.tsx           # Global error boundary
├── components/             # Reusable UI components
│   ├── ui/                 # Base UI components
│   │   ├── Button.tsx
│   │   ├── Input.tsx
│   │   ├── Card.tsx
│   │   └── Toast.tsx
│   ├── TaskCard.tsx        # Single task display
│   ├── TaskForm.tsx        # Create/edit form
│   ├── TaskList.tsx        # Task list container
│   └── Header.tsx          # App header with logout
├── lib/                    # Utilities and services
│   ├── api/
│   │   ├── client.ts       # API client
│   │   └── types.ts        # API types
│   ├── auth/
│   │   └── config.ts       # Better Auth config
│   └── hooks/
│       ├── useTasks.ts     # Task operations hook
│       └── useToast.ts     # Toast notification hook
├── middleware.ts           # Auth middleware
├── .env.example
├── package.json
├── tailwind.config.ts
├── tsconfig.json
└── next.config.ts
```

---

## Key Components

### TaskList

Displays all tasks with loading, empty, and error states.

```tsx
<TaskList
  tasks={tasks}
  onToggle={handleToggle}
  onEdit={handleEdit}
  onDelete={handleDelete}
  isLoading={isLoading}
  error={error}
  onRetry={refetch}
/>
```

### TaskForm

Handles task creation and editing.

```tsx
<TaskForm
  initialData={editingTask}
  onSubmit={handleSubmit}
  onCancel={handleCancel}
  isEditing={!!editingTask}
  isLoading={isSubmitting}
/>
```

### TaskCard

Displays a single task with actions.

```tsx
<TaskCard
  task={task}
  onToggle={onToggle}
  onEdit={onEdit}
  onDelete={onDelete}
/>
```

---

## API Integration

### Using the API Client

```typescript
import { api } from '@/lib/api/client';

// List tasks
const { tasks, count } = await api.tasks.list(userId);

// Create task
const newTask = await api.tasks.create(userId, {
  title: 'Buy groceries',
  description: 'Milk, eggs, bread',
});

// Toggle completion
const updatedTask = await api.tasks.toggle(userId, taskId);

// Update task
const edited = await api.tasks.update(userId, taskId, {
  title: 'Buy organic groceries',
});

// Delete task
await api.tasks.delete(userId, taskId);
```

### Using the useTasks Hook

```typescript
import { useTasks } from '@/lib/hooks/useTasks';

function TaskPage() {
  const { user } = useAuth();
  const {
    tasks,
    loading,
    error,
    createTask,
    updateTask,
    toggleTask,
    deleteTask,
    refetch,
  } = useTasks(user.id);

  // ...
}
```

---

## Validation Checklist

### UI Functionality

- [ ] Login redirects to task page on success
- [ ] Login shows error on invalid credentials
- [ ] Logout clears session and redirects to login
- [ ] Task list displays all user tasks
- [ ] Empty state shown when no tasks
- [ ] Loading spinner shown while fetching
- [ ] Error message with retry shown on fetch failure
- [ ] New task form validates title (required)
- [ ] New task appears in list after creation
- [ ] Task checkbox toggles completion status
- [ ] Completed tasks show visual distinction
- [ ] Edit mode pre-fills current values
- [ ] Cancel edit discards changes
- [ ] Save edit updates task in list
- [ ] Delete shows confirmation dialog
- [ ] Deleted task removed from list

### Authentication

- [ ] Unauthenticated access redirects to login
- [ ] JWT token attached to all API requests
- [ ] Token expiry redirects to login
- [ ] User can only see their own tasks

### Responsive Design

- [ ] Desktop (1024px+): Full layout
- [ ] Tablet (768-1023px): Adapted layout
- [ ] Mobile (<768px): Single column, touch-friendly

### Error Handling

- [ ] 401 error redirects to login
- [ ] 403 error shows permission denied message
- [ ] 404 error shows not found message
- [ ] 500 error shows generic error with retry
- [ ] Network error shows offline message

---

## Common Tasks

### Add a New Component

1. Create component in `components/`
2. Export from component's index if needed
3. Import and use in page or other component

### Add a New API Endpoint

1. Add types to `lib/api/types.ts`
2. Add method to `lib/api/client.ts`
3. Update hook if needed

### Add a New Page

1. Create folder in `app/(app)/` for protected
2. Create folder in `app/(auth)/` for public
3. Add `page.tsx` with component

### Update Styles

1. Use Tailwind utility classes inline
2. Add custom classes to `globals.css` if reusable
3. Update `tailwind.config.ts` for theme changes

---

## Testing Commands

```bash
# Run linter
npm run lint

# Run type check
npm run type-check

# Build for production
npm run build

# Start production server
npm start
```

---

## Troubleshooting

### "401 Unauthorized" on all requests

- Check if backend is running on correct port
- Verify NEXT_PUBLIC_API_URL is correct
- Check if auth token is being sent (DevTools → Network)

### "CORS error" in console

- Ensure backend has CORS configured for frontend URL
- Check if credentials mode is correct

### Styles not applying

- Check if Tailwind CSS is processing files
- Verify class names are correct
- Clear `.next` cache and restart

### Auth not persisting on refresh

- Check Better Auth cookie settings
- Verify BETTER_AUTH_SECRET matches backend
- Check browser cookie settings
