# Phase 1 Master Study Guide: Python, Git, & Algorithmic Foundations

This study guide contains all the technical concepts, syntax patterns, and system architectures covered during Phase 1 of your training.

---

## 1. Version Control & Git Architecture

Git is a **Distributed Version Control System (DVCS)**. Unlike centralized systems (like Google Drive), every local machine contains a complete copy of the entire repository's history database.

### The Three Trees of Git
Git manages files using three distinct areas:
1. **Working Directory:** The actual files you see and edit on your file system (e.g., your IDE).
2. **The Index (Staging Area):** A binary cache file (`.git/index`) that tracks the path, file permissions, and SHA-1 hash of changes preparing to be committed.
3. **The HEAD (Commit History):** The pointer to the last commit made in your currently checked-out branch.

### Key Git Operations Under the Hood
* **`git init`**: Instantiates a hidden `.git` directory containing object databases (`.git/objects`), reference pointers (`.git/refs`), and the local configuration file.
* **`git add .`**: Computes the cryptographic SHA-1 hash of modified files, writes the compressed file objects to the `.git/objects` database, and registers their hashes in the Index.
* **`git commit -m "msg"`**: Creates a permanent **Commit Object** containing pointers to the directory tree, author metadata, timestamp, commit message, and parent commit hashes (forming a Directed Acyclic Graph).
* **`git remote add <alias> <url>`**: Configures a lookup mapping in `.git/config` associating a string (usually `origin`) with a network endpoint.
* **`git branch -M main`**: Renames the default branch pointer from `master` to `main`.
* **`git push -u <remote> <branch>`**: Compares the local DAG with the remote database, packages missing commit objects, transmits them via HTTPS/SSH, and updates the remote branch pointer. The `-u` configures upstream tracking.

### Windows OS Line Endings Warning (CRLF vs LF)
* **CRLF (`\r\n`)**: Carriage Return + Line Feed (Windows standard).
* **LF (`\n`)**: Line Feed (Linux/Unix/macOS standard).
* **Git Handling**: Git stores files internally using LF. On Windows, Git warns that it will convert LF to CRLF upon checkout to ensure OS compatibility, but stores it as LF in the database.

---

## 2. Object-Oriented Programming (OOP) in Python

OOP is a programming paradigm that groups data (attributes) and behaviors (methods) into cohesive structures called **Objects**, rather than writing linear, procedural instructions.

### Core Terminology
* **Class:** A template or blueprint defining the structure (attributes and methods) of a data type.
* **Object (Instance):** An active, allocated chunk of memory structured according to its Class.
* **Constructor (`__init__`)**: A special initialization method called automatically when instantiating a new object. Used to bind initial state to the object.
* **`self` Pointer:** A reference to the specific object instance currently executing the code block. It allows methods to access and modify attributes belonging to that specific instance.

### Syntax Pattern
```python
class User:
    # Constructor
    def __init__(self, username):
        self.username = username  # Instance attribute
        self.is_active = True

    # Method
    def deactivate(self):
        self.is_active = False    # Mutates the state of 'self'

# Instantiation (Allocates memory for objects)
user1 = User("aashim_dev")

# Method Invocation (Dot Notation)
user1.deactivate()  # Under the hood: User.deactivate(user1)
print(user1.is_active)  # Output: False
```
*Note: Invocations must use dot notation (`object.method()`). Calling `method(object)` directly will raise a `NameError` because the method scope resides inside the class definition namespace.*

---

## 3. Advanced Python Concepts

### List & Dictionary Comprehensions
Syntactic constructs that optimize loop-based collection building into single statements. They run faster because the loop is executed in compiled C bytecode instead of Python interpreter loops.

```python
# List Comprehension Syntax:
# [expression for item in iterable if condition]
users = ["aashim", "admin", "test"]
active_users = [u.upper() for u in users if len(u) > 4] 
# Output: ['AASHIM', 'ADMIN']

# Dictionary Comprehension Syntax:
# {key_expr: value_expr for item in iterable}
user_lengths = {u: len(u) for u in users}
# Output: {'aashim': 6, 'admin': 5, 'test': 4}
```

### File Input/Output (I/O) & Streams
Accessing files requires opening a stream between system RAM and disk memory. Streams must be closed to release file locks and prevent resource leaks.
* **Context Manager (`with` statement):** Natively manages the lifecycle of the file stream. It guarantees that the stream's close routines are executed (even if exceptions occur inside the block).

```python
# Safe, modern File I/O
with open("data.txt", "r") as file:
    content = file.read()
# Stream is automatically closed here
```

### Exception Handling (`try / except`)
Defensive programming pattern to catch runtime exceptions and prevent thread execution crashes.
* **`try` Block:** Wraps operations that are prone to environmental or input failure.
* **`except` Block:** Catches specific exceptions (like `ZeroDivisionError`, `FileNotFoundError`) to execute recovery logic.

```python
try:
    result = 100 / user_input
except ZeroDivisionError:
    print("Zero division detected. Handling exception.")
```

---

## 4. Algorithmic Optimization & Data Structures

### Asymptotic Analysis (Big O Notation)
Measures **algorithmic scaling efficiency** relative to input size $N$ as $N \to \infty$.

| Complexity | Name | Execution Scaling Characteristics |
| :--- | :--- | :--- |
| **$O(1)$** | Constant | Operation counts do not change with input size. |
| **$O(\log N)$** | Logarithmic | Search space is divided by a factor (usually 2) at each step. |
| **$O(N)$** | Linear | Operations scale 1:1 with input size. |
| **$O(N^2)$** | Quadratic | Operations scale quadratically (nested iteration loops). |

### Hash Maps (Python Dictionaries)
An associative array data structure that maps keys to values.
* **Mechanism:** Key is processed through a hash function $\to$ generates a memory bucket index $\to$ retrieves/writes value directly in **$O(1)$ average time complexity**.
* **Trade-off:** High search performance ($O(1)$ time) requires allocating memory to track the bucket index array ($O(N)$ space).

### Two Sum Optimization Case Study

#### 1. Brute Force Code ($O(N^2)$ Time, $O(1)$ Space)
Uses nested loops to compare all possible element combinations.
```python
def two_sum(nums, target):
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                return [i, j]
```

#### 2. Hash Map Optimized Code ($O(N)$ Time, $O(N)$ Space)
Uses a single loop and stores visited elements in a dictionary to achieve constant-time lookups.
```python
def two_sum_optimized(nums, target):
    seen = {}
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i
```
