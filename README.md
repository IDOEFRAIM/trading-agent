# Multi-Agent Finance Trading System

This project uses LangGraph and OLLAMA to simulate a team of financial analysts and traders working together to make an investment decision.

## Architecture

The system consists of the following agents:
1.  **Data Scout**: Fetches stock prices, financials, and news using `yfinance`.
2.  **Technical Analyst**: Analyzes price trends and indicators.
3.  **Fundamental Analyst**: Analyzes financial health and ratios.
4.  **Sentiment Analyst**: Analyzes market sentiment from news.
5.  **Risk Manager**: Evaluates risks based on the analyses.
6.  **Head Trader**: Makes the final Buy/Sell/Hold decision.

## Setup

1.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

2.  **Environment Variables**:
    Create a `.env` file in the root directory and add your OpenAI API key:
    ```
    OPENAI_API_KEY=sk-...
    ```

## Usage

Run the main script:
```bash
python main.py
```
Enter a stock ticker (e.g., AAPL, NVDA) when prompted.

## Disclaimer

This tool is for educational and demonstration purposes only. It is not financial advice. Trading stocks involves risk.
