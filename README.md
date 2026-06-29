# Custom To-Do Backend Engine

A robust, enterprise-structured command-line interface (CLI) database engine built with pure Python. This project demonstrates clean architectural boundaries, data serialization, and defensive programming techniques.

## 🛠️ Architecture & Design Patterns

This application transitions away from monolithic scripting by implementing a **Layered Architecture (Separation of Concerns)**:

* **Presentation Layer (`main.py`)**: Manages CLI menus, user interactions, and console formatting. It remains entirely agnostic of how data is stored.
* **Business Logic Layer (`engine/actions.py`)**: Executes application constraints, computes auto-incrementing primary keys ($O(1)$ lookup concepts), and processes data modifications.
* **Data Access Layer (`engine/storage.py`)**: Directly handles disk I/O, serializing/deserializing live state into a permanent JSON flat-file database (`tasks.json`).

## 🚀 Features
* **Persistent State**: Data survives runtime termination via JSON flat-file persistence.
* **Crash-Resilient Integrity**: Implements rigorous error-handling guard rails against malformed types.
* **Isolated Environments**: Built using strict Python virtual environment setups.

## 📦 Installation & Setup
1. Clone the repository and navigate to the root directory.
2. Initialize and activate your virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate