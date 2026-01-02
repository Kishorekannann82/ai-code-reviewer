from langchain_core.prompts import ChatPromptTemplate
from config.llm import get_llm

# Initialize LLM
llm = get_llm()

# Performance review prompt
performance_prompt = ChatPromptTemplate.from_template("""
You are a performance optimization expert.

Review the following Python code and identify:
- Inefficient loops
- Unnecessary computations
- Poor time or space complexity
- Scalability concerns

Code:
```python
{code}
Suggest optimizations where applicable.
If no performance issues are found, say "Performance looks efficient."
""")

# Runnable chain
performance_chain = performance_prompt | llm

def review_performance(code: str) -> str:
    """
    Reviews code for performance and scalability issues.
    """
    result = performance_chain.invoke({"code": code})
    return result.content