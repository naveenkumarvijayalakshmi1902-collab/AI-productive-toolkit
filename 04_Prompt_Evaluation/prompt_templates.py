PROMPT_TEMPLATE = """
Role: {role}
Context: {context}
Task: {task}
Instructions: {instructions}
Constraints: {constraints}
Output format: {output_format}
"""

def build_prompt(**values):
    return PROMPT_TEMPLATE.format(**values)
