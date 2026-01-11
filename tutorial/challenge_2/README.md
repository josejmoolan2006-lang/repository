# Challenge 2: The Smart Librarian

## 🎯 Objective
Learn how to empower an agent with "Real-World Skills" by connecting it to Python functions (Tools). 

## 📖 The Scenario
You are building a Library Assistant. The LLM knows a lot about books generally, but it doesn't know what is currently sitting on your library's physical shelves. You need to provide it with a tool to "check the inventory."

## 🛠️ The Tool Concept
In the ADK, a **Tool** is just a Python function. The LLM sees the function's:
1. **Name:** Used to identify the action.
2. **Docstring:** Used to understand *when* and *how* to use it. (Critical!)
3. **Parameters:** What data the function needs to run.

## 🧪 Use-Case Test Questions
Test your agent with these prompts to see if it triggers the tool correctly:

| Scenario | User Input | Expected Result |
| :--- | :--- | :--- |
| **Tool Trigger** | "Is 'The Hobbit' available?" | The agent should call `check_book_inventory(title="The Hobbit")`. |
| **No Tool Needed** | "Who wrote 'The Hobbit'?" | The agent should answer directly (Tolkien) without calling the inventory tool. |
| **Parameter Extraction** | "Do you have any books by George Orwell?" | The agent should call `check_book_inventory(author="George Orwell")`. |
| **Multi-Step** | "Is '1984' in? If so, tell me a quote from it." | The agent should call the tool first, then use its internal knowledge for the quote. |