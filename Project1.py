def start_assistant():
    print("Simple AI Assistant running. Type 'exit' to stop.")
    
    # a new set of predefined rules
    bot_memory = {
        'hey': 'Hello! How can I help you?',
        'ping': 'pong',
        'status': 'All systems operational.',
        'creator': 'I was built by an intern.',
        'thanks': 'You are welcome!',
        'goodbye': 'Farewell!'
    }

    while True:
        text_in = input('User: ')
        
        # normalize text
        processed_text = text_in.strip().lower()
        
        if processed_text == 'exit':
            print("Assistant: Terminating session.")
            break
            
        # get the answer or use default fallback
        response = bot_memory.get(processed_text, "I'm not sure what you mean.")
        print(f"Assistant: {response}")

if __name__ == "__main__":
    start_assistant()
