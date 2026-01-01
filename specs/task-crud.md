# Phase I – Task CRUD Specification

## User Stories
- User task add kar sakta hai
- User tasks dekh sakta hai
- User task update kar sakta hai
- User task delete kar sakta hai
- User task complete / incomplete kar sakta hai

## Task Fields
- id: integer (auto generate)
- title: string (required)
- description: string (optional)
- completed: boolean

## Acceptance Criteria

### Add Task
- Title empty nahi ho sakta
- Description optional hai
- Task memory me save ho
- Success message show ho

### View Tasks
- Saare tasks list hon
- ID, title aur status show ho
- Status:
  - [✓] completed
  - [ ] pending

### Update Task
- ID ke zariye task select ho
- Title ya description update ho sake
- Invalid ID par error message aaye

### Delete Task
- ID ke zariye task delete ho
- Confirmation message aaye

### Mark Complete
- ID ke zariye status toggle ho
- Complete ↔ Pending
