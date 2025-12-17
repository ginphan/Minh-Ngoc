
import sys
import os

# Add parent dir to sys.path to find 'llm' module
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
sys.path.append(parent_dir)

try:
    from llm.gemini_wrapper import ask_llm
    
    print("--- Testing Gemini Integration ---")
    prompt = "Bạn là trợ lý LGP. Hãy trả lời ngắn gọn: 'Hello LGP' nếu bạn nhận được tin nhắn này."
    print(f"Sending prompt: {prompt}")
    
    response = ask_llm(prompt)
    
    print("\n--- Response from Gemini ---")
    print(response)
    print("----------------------------")
    
    if response:
        print("✅ SUCCESS: Received response from Gemini.")
    else:
        print("❌ FAILED: No response or empty response. Check API Key and internet connection.")
        
except ImportError as e:
    print(f"❌ FAILED: Could not import gemini_wrapper. Error: {e}")
except Exception as e:
    print(f"❌ FAILED: An unexpected error occurred. Error: {e}")
