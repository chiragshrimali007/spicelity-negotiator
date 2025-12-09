# Spicelity - AI Negotiator

**Automating wholesale spice negotiations using Agentic AI.**

## 🚀 The Problem
Wholesale spice trading involves constant, repetitive price negotiations. "Spicelity" automates this by using an AI agent that acts as a sales manager, checking real-time margins and negotiating deals with retailers via a chat interface.

## 🛠 Tech Stack
* **Backend:** Python (Flask)
* **AI Logic:** Vultr Serverless Inference (Llama 3 70B)
* **Memory & Database:** LiquidMetal Raindrop (SmartBuckets & SmartMemory)
* **Frontend:** HTML5, JavaScript (Fetch API), Tailwind CSS

## ⚙️ How It Works
1.  **User Input:** The retailer enters a spice type (e.g., Cumin) and an offer price.
2.  **Raindrop Check:** The system verifies the "base price" from the Raindrop database (mocked for prototype).
3.  **Vultr Decision:** The context is sent to Vultr's Llama 3 model, which acts as the negotiator. It decides to accept the offer or propose a counter-offer based on a 5% margin rule.
4.  **Response:** The AI's decision is displayed instantly on the dashboard.

## 📦 Setup Instructions
1.  Clone the repository.
2.  Install dependencies:
    ```bash
    pip install flask requests python-dotenv flask-cors
    ```
3.  Set up environment variables in `.env`:
    ```
    VULTR_API_KEY=your_key_here
    ```
4.  Run the application:
    ```bash
    python app.py
    ```

## 📄 License
MIT License