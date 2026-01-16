---
name: frontend-skill
description: Build pages, components, layouts, and styling for web applications. Use for structuring UI and creating responsive designs.
---

# Frontend Skill – Pages, Components, Layout, Styling

## Instructions

1. **Layout & Structure**
   - Define page layout (header, main, footer)
   - Use component-based architecture
   - Responsive design for mobile, tablet, desktop

2. **Components**
   - Buttons, forms, cards, lists, modals
   - Reusable and modular
   - Clear separation of concerns

3. **Styling**
   - Use CSS, Tailwind, or preferred framework
   - Consistent spacing, colors, and typography
   - Mobile-first approach

4. **Best Practices**
   - Keep components small and focused
   - Use semantic HTML
   - Avoid inline styles when possible
   - Ensure accessibility (ARIA roles, labels)

## Example Structure
```jsx
<main className="container mx-auto p-4">
  <Header />
  <section className="grid grid-cols-1 md:grid-cols-2 gap-6">
    <Card title="Feature 1" description="Description here" />
    <Card title="Feature 2" description="Description here" />
  </section>
  <Footer />
</main>
