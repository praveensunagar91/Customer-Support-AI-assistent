import requests
from langchain_core.tools import tool
from rag import search_knowledge

order_url =f"http://127.0.0.1:8001/orders"


@tool
def search_faq(query:str)->str:
    """
    Search customer support FAQ and company policies.

    Use this tool for questions about:
    returns, refunds, cancellation, shipping,
    payment methods and customer support.
    """

    results = search_knowledge(query)

    if not results['found']:
        return "NO_RELEVANT_INFORMATION_FOUND"

    return results['context']

@tool
def get_order_details(order_id:str)->str:
    """
    Get order details and delivery status.

    Use this tool when a customer asks about
    an existing order or delivery.
    """
    try:
        response = requests.get(f"{order_url}/{order_id}",timeout=10)

        response.raise_for_status()

        return str(response.json())

    except requests.RequestException:
        return "order service unavailable"
 