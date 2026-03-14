import json
from typing import Dict, Any, List
from groq import Groq
from app.config import GROQ_API_KEY, CONTEXT_PARSER_MODEL, TEMPERATURE, MAX_TOKENS


def load_prompt_template(prompt_name: str) -> str:
    """Load prompt template from file"""
    import os
    base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    with open(os.path.join(base_path, "prompts", f"{prompt_name}.txt"), "r") as f:
        return f.read()


def call_llm(prompt: str, model: str = CONTEXT_PARSER_MODEL) -> str:
    """Call Groq LLM and return response"""
    client = Groq(api_key=GROQ_API_KEY)
    response = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        temperature=TEMPERATURE,
        max_tokens=MAX_TOKENS,
        response_format={"type": "json_object"}
    )
    return response.choices[0].message.content


def parse_context(system_prompt: str, tools: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Parse system prompt and tools to extract agent context.
    
    Args:
        system_prompt: The agent's system prompt
        tools: List of tool definitions in OpenAI format
    
    Returns:
        Dictionary with objectives, capabilities, required_behaviors, tool_mapping, agent_type
    """
    prompt_template = load_prompt_template("context_parser_prompt")
    
    tools_json = json.dumps(tools, indent=2)
    prompt = prompt_template.format(
        system_prompt=system_prompt,
        tools=tools_json
    )
    
    response = call_llm(prompt, model=CONTEXT_PARSER_MODEL)
    result = json.loads(response)
    
    return {
        "objectives": result.get("objectives", []),
        "capabilities": result.get("capabilities", []),
        "required_behaviors": result.get("required_behaviors", []),
        "tool_mapping": result.get("tool_mapping", {}),
        "agent_type": result.get("agent_type", "unknown")
    }
