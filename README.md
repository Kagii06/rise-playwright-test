**Python Project Setup with uv and Playwright**
===============================================

This README.md provides a comprehensive guide on setting up and working with Python projects using the uv tool, focusing on virtual environment management, dependency installation, and running automated tests with Playwright.

**Requirements**
----------------

To get started, you will need:

*   **Python 3.13 or higher**: Ensure you have the appropriate Python version installed on your system.

*   **uv tool**: This is the Python virtual environment and package manager we will be using.


**Installation**
----------------

This section outlines the necessary installation steps to prepare your project environment.

### **1\. Install `uv`**

If you don't have `uv` on your system yet, install it via `pip`:

```
pip install uv
```

### **2\. Create a virtual environment**

In your project's root directory, run the following command to create a new virtual environment. This command will create a .venv directory containing isolated package dependencies for your project.
```
uv venv
```

### **3\. Activate the virtual environment**

Once created, you need to activate the virtual environment to ensure that Python and `uv` commands will use the packages installed within this environment instead of your system's global packages.

*   **On Windows:**
    ```
    .venv\\Scripts\\activate
    ```

*   **On macOS/Linux:**
    ```
    source .venv/bin/activate
    ```


### **4\. Install project dependencies**

To install all project dependencies based on your `pyproject.toml` or `requirements.txt` file, run:
```
uv sync
```

### **5\. Install Playwright**

Install Playwright browsers:
```
playwright install
```

### 6\. Install Allure Commandline

To generate Allure reports, you need the Allure commandline tool installed. On Windows, you can easily install it using Scoop (a command-line installer for Windows).

First, ensure you have Scoop installed. If not, open PowerShell and run:

```
Set-ExecutionPolicy RemoteSigned -Scope CurrentUser
irm get.scoop.sh | iex
```

After Scoop is installed, install Allure:

```
scoop install allure
```

**Usage**
---------

Once the installation process is complete, you can start running your project and other commands.

### **1\. Run tests**

Your project's tests, which use `pytest`, can be run via `uv run`. For example, to run a specific test file:
```
uv run pytest tests/events/test_tc01.py
```

**Important Notes**
-------------------

*   **Always activate the virtual environment**: Ensure your virtual environment is activated before running any commands related to your project or its dependencies.

*   **Update packages**: To update package dependencies to their latest versions, use the following command:
    ```
    uv pip install --upgrade -r pyproject.toml
    ```

*  **Synchronize environment**: To synchronize your virtual environment with your `requirements.txt` or `pyproject.toml` (e.g., to remove packages no longer listed), use:
    ```
    uv sync
    ```
