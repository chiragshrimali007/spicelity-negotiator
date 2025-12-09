import os
import requests
from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Initialize Flask app
app = Flask(__name__)
CORS(app)

# Load API keys from environment
raindrop_api_key = os.getenv("RAINDROP_API_KEY")

vultr_api_key = os.getenv("VULTR_API_KEY")

VULTR_INFERENCE_URL = "https://api.vultr.com/v2/llm/llama3-70b-inference" # Placeholder URL, replace with actual

def get_price_from_raindrop(spice_name: str) -> float | None:
    """
    Mock function to simulate fetching a spice's base price from LiquidMetal Raindrop.
    In a real application, this would make an API call to Raindrop.
    """
    # Note: The 'raindrop_api_key' is available here if needed for a real API call.
    mock_price_database = {
        "cinnamon": 120.50,
        "turmeric": 85.00,
        "saffron": 5500.00,
        "paprika": 70.25,
        "cumin": 95.50
    }
    return mock_price_database.get(spice_name.lower())


def negotiate_spice_deal(customer_offer: float, spice_type: str) -> str:
    """
    Constructs a prompt for Vultr's Llama 3.1 70B model and
    sends it to the Vultr API to negotiate a spice deal.
    """
    base_price = get_price_from_raindrop(spice_type)

    if base_price is None:
        return f"Sorry, we could not find the spice '{spice_type}' in our inventory."
    
    # Construct the persona and initial prompt
    prompt_persona = "You are a sales manager for 'Spicelity', a premium spice retailer. Your goal is to negotiate a fair deal while maintaining profitability and customer satisfaction."
    
    if customer_offer < base_price:
        # Counter-offer scenario
        prompt_negotiation = (
            f"A customer has offered {customer_offer:.2f} for {spice_type}. "
            f"Our current base price for {spice_type} is {base_price:.2f}. "
            "Please politely counter-offer, explaining that our prices reflect the premium quality and sourcing of our spices, "
            "and suggest a revised price that is closer to our base price but still shows goodwill. "
            "Keep the response concise and professional."
        )
    else:
        # Accept offer scenario
        prompt_negotiation = (
            f"A customer has offered {customer_offer:.2f} for {spice_type}. "
            f"Our current base price for {spice_type} is {base_price:.2f}. "
            "This is a fair offer. Please confirm the deal, express your appreciation, "
            "and briefly mention the quality of our spices. Keep the response concise and professional."
        )
            
    full_prompt = f"{prompt_persona}\n\n{prompt_negotiation}"

    headers = {
        "Authorization": f"Bearer {vultr_api_key}",
        "Content-Type": "application/json"
    }
    
    payload = {
        "prompt": full_prompt,
        "max_tokens": 150 # Limit response length for conciseness
    }

    try:
        # This part remains a placeholder as we cannot call the actual Vultr API
        # In a real scenario, the following lines would be active:
        # response = requests.post(VULTR_INFERENCE_URL, headers=headers, json=payload)
        # response.raise_for_status() 
        # generated_text = response.json().get("generated_text", "No response generated.")
        
        # Simulating a response for demonstration purposes:
        if customer_offer < base_price:
            generated_text = f"Thank you for your offer on {spice_type}. While your offer of {customer_offer:.2f} is a bit below our base price of {base_price:.2f}, we appreciate your interest. Given the exceptional quality, we can offer it to you for { (base_price + customer_offer) / 2 :.2f}."
        else:
            generated_text = f"Excellent! We accept your offer of {customer_offer:.2f} for our premium {spice_type}. Thank you for your business. You will love the quality."

        return generated_text
    except requests.exceptions.RequestException as e:
        return f"Error communicating with Vultr LLM: {e}"

# --- API Endpoints ---

@app.route('/')
def index():
    """
    Welcome endpoint to verify the server is running.
    """
    return jsonify({"message": "Flask API is running!"})

@app.route('/generate', methods=['POST'])
def generate_text():
    """
    Endpoint to receive a prompt, retrieve data from Raindrop,
    and generate text using Vultr's LLM.
    """
    # 1. Get prompt from the incoming request
    data = request.get_json()
    if not data or 'prompt' not in data:
        return jsonify({"error": "Missing 'prompt' in request body"}), 400
    
    prompt = data['prompt']

    # 2. (Placeholder) Retrieve relevant data from LiquidMetal Raindrop
    try:
        context_data = {"simulated_raindrop_data": "Information related to " + prompt}
    except requests.exceptions.RequestException as e:
        return jsonify({"error": f"Failed to retrieve data from Raindrop: {e}"}), 500

    # 3. (Placeholder) Send prompt and context to Vultr Serverless Inference
    try:
        generated_text = f"This is the generated text for prompt: '{prompt}' using context: {context_data}"
    except requests.exceptions.RequestException as e:
        return jsonify({"error": f"Failed to generate text with Vultr: {e}"}), 500
    
    # 4. Return the result
    return jsonify({
        "prompt": prompt,
        "retrieved_context": context_data,
        "generated_text": generated_text
    })

@app.route('/api/negotiate', methods=['POST'])
def negotiate_deal_endpoint():
    """
    Endpoint to negotiate a spice deal using the Vultr LLM.
    Expects JSON with 'customer_offer' (float) and 'spice_type' (string).
    """
    data = request.get_json()

    if not data:
        return jsonify({"error": "Request body must be JSON."}), 400

    customer_offer = data.get('customer_offer')
    spice_type = data.get('spice_type')

    if not isinstance(customer_offer, (int, float)) or not isinstance(spice_type, str):
        return jsonify({"error": "Invalid input. 'customer_offer' must be a number and 'spice_type' a string."}), 400
    
    if not vultr_api_key:
        return jsonify({"error": "VULTR_API_KEY is not set in environment variables."}), 500

    negotiation_response = negotiate_spice_deal(float(customer_offer), spice_type)
    
    return jsonify({"negotiation_response": negotiation_response})

# --- Main execution ---

if __name__ == '__main__':
    # Check if API keys are loaded
    if not raindrop_api_key or not vultr_api_key:
        print("Error: RAINDROP_API_KEY or VULTR_API_KEY not found.")
        print("Please ensure you have a .env file with these keys.")
    else:
        print("API keys loaded successfully.")
    
    app.run(debug=True, port=5000)

