# ServiceHub Design

## Story
ServiceHub is a ticket system for a company. There are three kinds of users: USer who uses And IT service form the company, employees and managers. An User raises a ticket with a title, a description and a category (for example Finance or Technical) along with priority column low, medium or high. A new ticket starts as Open and has no assignee. A manager sees unassigned tickets and assigns each one to an employee. The assigned employee moves it to OPEN,IN_PROGRESS, RESOLVED, CLOSED when employee look into it. When everyone is satisfied, the ticket is Closed. Anyone involved in a ticket can add comments on it. A ticket has only 1 owner/user but a user can have multiple tickets.

Scenario: An employee's laptop stops working.
1. Customer: Rahul works in the sales department. His laptop stops working, so he raises a ticket: "Laptop not starting."
2. Manager: Amit, the IT support manager, sees Rahul's request and assigns it to a support employee.
3. Employee: Priya, an IT support technician, receives the ticket and starts working on it.
4. Employee: Priya resolves the issue.
5. Customer: Rahul confirms the issue is fixed, and the ticket is closed.

## Tables

### Category
- name (text, max 100, unique)

### User
- role (CUSTOMER / EMPLOYEE / MANAGER, default CUSTOMER)
- plus Django's built-in username, email, password, etc.

### ServiceRequest
- title
- description
- status
- priority
- created_at
- updated_at
- owner
- assigned_to
- category

## Endpoints
(write here)

## Design changelog
(write here)


### Open questions
- Can an employee see other people's tickets, or only their own?
- Can a ticket be reassigned to someone else?
- Can a Closed ticket be reopened?