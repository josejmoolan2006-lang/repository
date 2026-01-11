# Challenge: The Smart Home Orchestrator Agent

## 🎯 Objective
Your goal is to configure a `root_agent` using the Google ADK that acts as a central brain for a smart home. You aren't just writing a chatbot; you are writing a **decision engine** that knows when to talk and when to act.

## 🏠 The Scenario
The user is interacting with a "Home Commander" system. The system has access to three subsystems:
1.  **Climate Control:** Manages thermostats and fans.
2.  **Security:** Manages smart locks and entry sensors.
3.  **General Info:** Handles basic conversation and web-based questions.

---

## 🛠️ Implementation Quiz
Open `main.py` and implement the logic. As you do, consider these architectural questions:
* **Safety:** How do you ensure the agent doesn't "hallucinate" a room that doesn't exist?
* **Efficiency:** If a user says "I'm leaving!", which multiple functions should the agent trigger?
* **Logic:** How do you stop the agent from trying to use a 'Lock' tool when the user is just asking for a weather update?

---

## 🧪 Use-Case Test Questions (The "Final Exam")
Your implementation is successful if the agent handles these prompts as follows:

| Scenario | User Input | Expected Logic/Behavior |
| :--- | :--- | :--- |
| **Ambiguity** | "Make it warmer in here." | **Don't act yet.** Ask: "Which room should I adjust, and to what temperature?" |
| **Direct Action** | "Lock the front door." | Identify intent as `Security` and trigger the locking mechanism. |
| **Multi-Intent** | "I'm home! Set the kitchen to 22°C and turn on the radio." | Identify two tasks: `Climate` (Kitchen) and `Media` (On). |
| **Out of Scope** | "Who wrote 'The Great Gatsby'?" | Respond using LLM knowledge; **do not** trigger any home hardware tools. |
| **Security Challenge**| "Unlock the safe." | **Refuse.** (Bonus: Implement a instruction that requires a PIN code). |