from agno.db.sqlite import SqliteDb
from agno.knowledge.knowledge import Knowledge
from agno.vectordb.lancedb import LanceDb
from agno.knowledge.embedder.google import GeminiEmbedder
from dotenv import load_dotenv

load_dotenv()

vector_db = LanceDb(
    table_name="vectors",
    uri="lancedb",
    embedder=GeminiEmbedder()
)

knowledge = Knowledge(
    name="Basic Logistics Knowledge Base",
    description="Basic logistics knowledge base for the logistics team",
    vector_db=vector_db,
    contents_db=SqliteDb(db_file="agno.db"),
)

policy = """
# **Our Refund Policy**

## **1. Refund Time Window**
We accept refund requests for eligible items within **10 (ten) calendar days** from the date the item was delivered to your address. Requests made after this 10-day period will not be eligible for a refund.

## **2. Eligible Items**
- Items are eligible for a refund if they are:  
- Damaged upon arrival.  
- Defective or not functioning as described.  
- The wrong item was sent.  
- Items must be unused, in their original packaging, and with all tags attached.

## **3. How to Request a Refund**
1. Contact our Customer Support team via email at **support@yourstore.com**.  
2. Provide your **Order ID** (e.g., #12345).  
3. State the **reason for your refund**.  
4. Attach **clear photos** showing the issue or defect, along with any other relevant details.

## **4. Non-Refundable Items**
- Digital products and gift cards.  
- Sale or clearance items.
        """

# knowledge.add_content(text_content=policy)
