# AI-Assisted Development Documentation

## 🤖 AI Tools Used
- **Gemini (Google):** Used for high-level architecture planning, debugging complex networking errors, and generating documentation.
- **GitHub Copilot / ChatGPT:** Used for inline code completion, generating boilerplate syntax for `Typer` and `Rich`, and writing unit tests.

---

## 📝 Prompt Engineering Examples

### Phase 1: Planning & Architecture
**Context:** I needed to select the best libraries for a modern CLI, avoiding outdated tools like `argparse`.

* **Prompt:** "Act as a senior Python developer. I want to build a professional CLI tool for network scanning. Compare `argparse` vs `Typer` for the command interface, and suggest a library for rendering modern terminal UI elements like spinners and tables. What is the standard project structure for a Python CLI application?"
* **Result:** Gemini recommended the `Typer` + `Rich` stack and provided a standard directory tree (src/tests/workflows), which became the foundation of the project.

### Phase 2: Implementation (Networking Logic)
**Context:** I needed to implement the core ARP scan logic using `scapy` but wanted to ensure it was visually appealing.

* **Prompt:** "Write a Python script using `scapy` to perform an ARP broadcast scan on a local subnet (e.g., 192.168.1.0/24). The script should collect IP and MAC addresses from responses and display them in a formatted table using the `rich` library. Include error handling for permission issues."
* **Result:** The AI provided a working prototype that integrated raw packet manipulation with a user-friendly UI.

### Phase 3: Debugging (Driver Issues)
**Context:** I encountered a low-level driver error on Windows regarding `winpcap/libpcap`.

* **Prompt:** "I am getting a `RuntimeError: Sniffing and sending packets is not available at layer 2` when running Scapy on Windows. Analyze this error. Does Scapy require specific drivers to access the network card on Windows 11?"
* **Result:** Gemini correctly identified that the Npcap driver was missing or not installed in "WinPcap API-compatible Mode" and provided the specific installation steps to fix the layer 2 access issue.

### Phase 4: CI/CD & Testing
**Context:** I needed to write tests for networking code that cannot run in a GitHub Actions cloud environment (since they don't allow raw socket access).

* **Prompt:** "Create a `pytest` test suite for this network scanner. Since I cannot perform actual ARP broadcasts in GitHub Actions CI/CD, show me how to mock the `scapy.srp` response and the MAC vendor lookup function to test the data parsing logic in isolation."
* **Result:** The AI generated a test file using `unittest.mock` to simulate network responses, allowing the CI pipeline to pass without needing real network hardware.

---

## 🧠 Reflection & Impact

### What went well?
AI was incredibly efficient at handling **boilerplate code**. Setting up the `Typer` command structure, the `Rich` progress bars, and the initial GitHub Actions workflow file would have taken hours of manual typing. AI generated these skeletons in seconds, allowing me to focus on the logic.

### Challenges encountered
The biggest challenge was **hardware/driver dependency**. AI can write valid Python code, but it cannot see the host machine's configuration. When Scapy failed due to the missing Npcap driver, the AI initially suggested code changes. I had to realize this was an environmental issue, not a code issue.

### Conclusion
AI serves as an excellent "Junior Developer" partner—great at writing syntax and generating templates, but the "Senior Developer" (me) is still required to handle architectural decisions, environment configuration, and complex debugging.