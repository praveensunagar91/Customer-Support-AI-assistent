from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate,MessagesPlaceholder
from langchain_core.messages import HumanMessage,AIMessage
from schemas import SupportResponse
from langchain.agents import create_agent
from tools import get_order_details,search_faq
from dotenv import load_dotenv

load_dotenv()

tools = [search_faq,get_order_details]

chat_model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

prompt = ChatPromptTemplate.from_messages([
    (
         "system",
        """
        You are a professional customer support assistant
        for ABC Shopping.

        Your responsibilities:

        1. Answer customer questions politely.
        2. Use search_faq for company policies.
        3. Use get_order_status for order-related queries.
        4. Never invent order information.
        5. Never invent company policies.
        6. If the FAQ tool returns
           NO_RELEVANT_INFORMATION_FOUND,
           explain that the information is unavailable.
        7. If an order is not found, inform the customer.
        8. If an API is unavailable, do not invent results.
        9. Use conversation history to understand follow-up
           questions.
        10. Ask for an order ID if it is required but missing.

        Only use the tools when appropriate.
        """
    ),
    (
        MessagesPlaceholder(
            variable_name="chat_history"
        )
    ),
    (
        "human","{input}"
    ),
    MessagesPlaceholder(
        variable_name="agent_scratchpad"
    )
])

structured_llm = chat_model.with_structured_output(SupportResponse)


#tool_agent = chat_model.bind_tools(tools)

tool_agent = create_agent(
    model=chat_model,
    tools=tools,
    system_prompt="""
    You are a customer support assistant.

    1. Use search_faq for company policies.
    2. Use get_order_details for order queries.
    3. Never invent order information.
    4. Never invent company policies.
    5. If order is not found, inform the customer.
    6. If information is unavailable, inform the customer.
    7. Use conversation history for follow-up questions.
    """
)


#converstion memeory

conversation_store = {}

def get_chat_history(session_id):

    if session_id not in conversation_store:
        conversation_store[session_id] = []

    return conversation_store[session_id]


#chatbot function

def chat_with_customer(session_id: str, user_message: str):

    history = get_chat_history(session_id)

    # Add current message to conversation
    messages = history + [
        HumanMessage(content=user_message)
    ]

    # Execute agent
    agent_result = tool_agent.invoke({
        "messages": messages
    })

    # Get final AI response
    agent_answer = agent_result["messages"][-1].content

    # Generate structured response
    response = structured_llm.invoke(
        f"""
        Convert this answer into the required JSON structure.

        Customer question: {user_message}

        Agent answer: {agent_answer}

        Do not invent information.
        """
    )

    # Save history
    history.append(HumanMessage(content=user_message))
    history.append(AIMessage(content=agent_answer))

    conversation_store[session_id] = history[-20:]

    return response.model_dump()