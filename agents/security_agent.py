from langchain_core.prompts import ChatPromptTemplate
from config.llm import get_llm

# Initialize LLM
llm = get_llm()

# Security review prompt
security_prompt = ChatPromptTemplate.from_template("""
You are a security-focused software engineer.

Analyze the following Python code for security vulnerabilities such as:
- Hardcoded credentials or secrets
- Insecure authentication or authorization logic
- Missing input validation
- Injection risks
- Unsafe file or system access

Code:
```python
{code}
Return findings as clear bullet points.
If no security issues are found, say "No critical security issues detected."
""")

# Runnable chain
security_chain = security_prompt | llm

def review_security(code: str) -> str:
    """
    Reviews code for security vulnerabilities.
    """
    result = security_chain.invoke({"code": code})
    return result.content