from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.messages import HumanMessage, SystemMessage
from src.state import AgentState
from src.tools import get_stock_prices, get_financials, get_key_ratios, get_news
import json

# Initialize LLM
llm = ChatOllama(model="llama3")

# --- Prompts ---

technical_analyst_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are an expert Technical Analyst. Your goal is to analyze historical price data and identify trends, support/resistance levels, and potential entry/exit points. You use indicators like SMA, RSI, MACD (conceptually) based on the data provided. Be precise and concise."),
    ("human", "Analyze the following stock price data for {ticker}:\n{prices}")
])

fundamental_analyst_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are an expert Fundamental Analyst (Warren Buffett style). Your goal is to analyze the financial health of a company. Look at revenue, earnings, P/E ratio, debt, and margins. Determine if the company is undervalued or overvalued."),
    ("human", "Analyze the following financial data for {ticker}:\nFinancials:\n{financials}\n\nKey Ratios:\n{ratios}")
])

sentiment_analyst_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are an expert Sentiment Analyst. Your goal is to gauge the market sentiment based on recent news headlines. Is the news positive, negative, or neutral? Are there any major red flags or catalysts?"),
    ("human", "Analyze the following news for {ticker}:\n{news}")
])

risk_manager_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a Risk Manager. Your job is to evaluate the risks associated with a potential trade. Consider volatility, market conditions, and the analyses provided by the other agents. Provide a risk assessment (Low, Medium, High) and any warnings."),
    ("human", "Review the following analyses for {ticker}:\nTechnical Analysis: {technical_analysis}\nFundamental Analysis: {fundamental_analysis}\nSentiment Analysis: {sentiment_analysis}")
])

head_trader_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are the Head Trader. You make the final decision. Review the reports from the Technical Analyst, Fundamental Analyst, Sentiment Analyst, and Risk Manager. Decide whether to BUY, SELL, or HOLD. Provide a clear reasoning and a confidence level (0-100%)."),
    ("human", "Make a trading decision for {ticker} based on the following reports:\n\nTechnical Analysis:\n{technical_analysis}\n\nFundamental Analysis:\n{fundamental_analysis}\n\nSentiment Analysis:\n{sentiment_analysis}\n\nRisk Assessment:\n{risk_assessment}")
])

# --- Node Functions ---

def data_scout_node(state: AgentState):
    """
    Collects data from tools and updates the state.
    """
    ticker = state["ticker"]
    prices = get_stock_prices(ticker)
    financials = get_financials(ticker)
    ratios = get_key_ratios(ticker)
    news = get_news(ticker)
    
    return {
        "data": {
            "prices": prices,
            "financials": financials,
            "ratios": ratios,
            "news": news
        }
    }

def technical_analyst_node(state: AgentState):
    ticker = state["ticker"]
    prices = state["data"]["prices"]
    
    chain = technical_analyst_prompt | llm
    result = chain.invoke({"ticker": ticker, "prices": prices})
    
    return {"messages": [result]}

def fundamental_analyst_node(state: AgentState):
    ticker = state["ticker"]
    financials = state["data"]["financials"]
    ratios = state["data"]["ratios"]
    
    chain = fundamental_analyst_prompt | llm
    result = chain.invoke({"ticker": ticker, "financials": financials, "ratios": ratios})
    
    return {"messages": [result]}

def sentiment_analyst_node(state: AgentState):
    ticker = state["ticker"]
    news = state["data"]["news"]
    
    chain = sentiment_analyst_prompt | llm
    result = chain.invoke({"ticker": ticker, "news": news})
    
    return {"messages": [result]}

def risk_manager_node(state: AgentState):
    ticker = state["ticker"]
    messages = state["messages"]
    
    # Extract previous analyses from messages
    # Assuming order: Technical, Fundamental, Sentiment
    # This is a simplification; in a real graph, we might store these in state explicitly
    tech_analysis = messages[-3].content
    fund_analysis = messages[-2].content
    sent_analysis = messages[-1].content
    
    chain = risk_manager_prompt | llm
    result = chain.invoke({
        "ticker": ticker,
        "technical_analysis": tech_analysis,
        "fundamental_analysis": fund_analysis,
        "sentiment_analysis": sent_analysis
    })
    
    return {"messages": [result]}

def head_trader_node(state: AgentState):
    ticker = state["ticker"]
    messages = state["messages"]
    
    tech_analysis = messages[-4].content
    fund_analysis = messages[-3].content
    sent_analysis = messages[-2].content
    risk_assessment = messages[-1].content
    
    chain = head_trader_prompt | llm
    result = chain.invoke({
        "ticker": ticker,
        "technical_analysis": tech_analysis,
        "fundamental_analysis": fund_analysis,
        "sentiment_analysis": sent_analysis,
        "risk_assessment": risk_assessment
    })
    
    return {"messages": [result]}
