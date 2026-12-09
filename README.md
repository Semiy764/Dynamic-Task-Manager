# Dynamic Task Manager

A Python-based dynamic task management system implemented using **Min-Heap and Max-Heap** data structures.

This project was developed as part of the *Data Structures and Algorithms* course. It demonstrates the implementation of a dual-heap priority queue that supports efficient task insertion, priority modification, cancellation, and retrieval of tasks with minimum or maximum priority.

## Overview

The system manages a collection of tasks, where each task has:
- A unique ID assigned automatically when it is added.
- A numerical priority that can be positive, negative, or zero.
- An active or inactive status depending on whether it has been removed from the system.

The implementation maintains two synchronized binary heaps to provide efficient access to both minimum and maximum priority tasks.

## Data Structures

The system uses the following data structures:

### 1. Max-Heap
Maintains the task with the highest priority at the root.

### 2. Min-Heap
Maintains the task with the lowest priority at the root.

### 3. Position Arrays
Two auxiliary arrays, `pos_max` and `pos_min`, maintain the current index of each task in the corresponding heap.

These arrays allow direct access to a task by its ID without requiring a linear search.

### Task Representation

Each task is represented by a `Task` object containing:

- `id`: Unique task identifier.
- `prio`: Current task priority.

## Supported Operations

| Operation | Description |
|---|---|
| `ADD p` | Adds a new task with priority `p`. |
| `CHANGE id p` | Updates the priority of an active task. |
| `CANCEL id` | Removes an active task from the system. |
| `POP_MIN` | Removes and returns the ID of the minimum-priority task. |
| `POP_MAX` | Removes and returns the ID of the maximum-priority task. |

### Tie-Breaking Rule

When multiple tasks have the same priority, the task with the smaller ID is selected first.

This rule applies to both `POP_MIN` and `POP_MAX`.

## Time Complexity

Let `n` represent the number of active tasks.

| Operation | Time Complexity |
|---|---|
| ADD | O(log n) |
| CHANGE | O(log n) |
| CANCEL | O(log n) |
| POP_MIN | O(log n) |
| POP_MAX | O(log n) |

**Space Complexity:** O(Q), where Q is the total number of operations.

## Implementation Details

The implementation is written in Python 3 and uses manually implemented heap operations.

Key implementation features include:

- Array-based binary heap implementation.
- Custom heapify-up and heapify-down operations.
- Position tracking for efficient task lookup.
- Synchronization between Min-Heap and Max-Heap.
- Direct removal of tasks from both heaps.
- Efficient priority updates without linear searching.

Built-in priority queue implementations and sorting utilities are not used for the core data structure.

## Input and Output Format

The first input line contains an integer `Q`, representing the number of operations.

Each subsequent line contains one of the supported operations.

Example input:

```text
8
ADD 40
ADD 10
ADD 70
POP_MAX
CHANGE 2 90
ADD 30
POP_MIN
POP_MAX
```

Example output:

```text
3
1
2
```

## Requirements

- Python 3.x
- No external libraries required.

## How to Run

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/Dynamic-Task-Manager.git
```

Navigate to the project directory:

```bash
cd Dynamic-Task-Manager
```

Run the program:

```bash
python main.py
```

Enter the input through standard input.

## Project Structure

```text
Dynamic-Task-Manager/
│
├── main.py
└── README.md
```

## Learning Objectives

This project focuses on:

- Binary Heap implementation.
- Priority Queue design.
- Maintaining multiple data structure invariants.
- Efficient insertion and deletion.
- Updating keys in a heap.
- Auxiliary arrays and position tracking.
- Time and space complexity analysis.

## Author

Developed as an individual academic project for the **Data Structures and Algorithms** course.

---

*This project demonstrates the design and implementation of a synchronized dual-heap priority queue using fundamental data structure concepts.*