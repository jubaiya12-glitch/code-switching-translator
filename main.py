from src.code_switch_handler import CodeSwitchHandler

def main():
    """
    Main function to run the code-switching translator
    """
    print("=" * 60)
    print("   MULTI-LANGUAGE CODE-SWITCHING TRANSLATION SYSTEM")
    print("=" * 60)
    
    # Initialize the handler
    print("\nInitializing translator...")
    target_lang = input("Enter target language code (e.g., 'en' for English, 'es' for Spanish): ").strip()
    
    if not target_lang:
        target_lang = 'en'  # Default to English
    
    handler = CodeSwitchHandler(target_language=target_lang)
    print(f"✓ Translator ready! Target language: {target_lang}")
    
    # Main loop
    while True:
        print("\n" + "-" * 60)
        text = input("\nEnter text to translate (or 'quit' to exit): ")
        
        if text.lower() in ['quit', 'exit', 'q']:
            print("\nThank you for using the translator. Goodbye!")
            break
        
        if not text.strip():
            print("Please enter some text.")
            continue
        
        # Process the text
        result = handler.process_text(text)
        
        print("\n" + "=" * 60)
        print("RESULT:")
        print(f"Original:   {result['original']}")
        print(f"Translated: {result['translated']}")
        print("=" * 60)

if __name__ == "__main__":
    main()