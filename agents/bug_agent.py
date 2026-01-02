from langchain_core.prompts import ChatPromptTemplate
from config.llm import get_llm

# Initialize LLM
llm = get_llm()

# Bug review prompt
bug_prompt = ChatPromptTemplate.from_template("""
You are a senior software engineer.

Review the following Python code and identify:
- Logical bugs
- Edge case issues
- Incorrect assumptions
- Potential runtime errors

Code:
```python
{code}
Return the issues as clear bullet points.
If no issues are found, say "No major bugs detected."
""")

#Runnable chain (modern LangChain)
bug_chain = bug_prompt | llm

def review_bugs(code: str) -> str:
    """
    Reviews code for logical bugs and errors.
    """
    result = bug_chain.invoke({"code": code})
    return result.content