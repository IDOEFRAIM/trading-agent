import os
from dotenv import load_dotenv
from src.graph import app

# Load environment variables
load_dotenv()

def main():
    print("--- Multi-Agent Finance Trading System ---")

    ticker = input("Enter the stock ticker (e.g., AAPL, TSLA, MSFT): ").upper()
    if not ticker:
        print("Ticker cannot be empty.")
        return

    print(f"\nStarting analysis for {ticker}...\n")
    
    initial_state = {"ticker": ticker, "messages": [], "data": {}}
    
    # Run the graph
    try:
        result = app.invoke(initial_state)
        
        # Print the final decision from the Head Trader
        final_message = result["messages"][-1]
        print("\n--- Final Trading Decision ---\n")
        print(final_message.content)
        
        # Option to see full report
        show_details = input("\nDo you want to see the detailed reports from all agents? (y/n): ").lower()
        if show_details == 'y':
            print("\n--- Detailed Reports ---\n")
            for msg in result["messages"]:
                print(f"\n*** {type(msg).__name__} ***\n") # Simplified, ideally we'd label them better
                print(msg.content)
                print("-" * 50)
                
    except Exception as e:
        print(f"An error occurred during execution: {e}")

if __name__ == "__main__":
    main()
