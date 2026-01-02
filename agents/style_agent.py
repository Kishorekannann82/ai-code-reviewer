from langchain_core.prompts import ChatPromptTemplate
from config.llm import get_llm

# Initialize LLM
llm = get_llm()

# Style & readability review prompt
style_prompt = ChatPromptTemplate.from_template("""
You are a senior Python developer.

Review the following Python code for:
- Code readability
- Naming conventions
- PEP8 compliance
- Maintainability and structure
- Documentation and comments

Code:
```python
{code}
Provide clear suggestions.
If the code is well-written, say "Code style and readability are good."
""")

# Runnable chain

style_chain = style_prompt | llm

def review_style(code: str) -> str:
    """
    Reviews code for style, readability, and best practices.
    """
    result = style_chain.invoke({"code": code})
    return result.content