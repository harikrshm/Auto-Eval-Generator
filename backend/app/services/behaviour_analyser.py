import json
from typing import Dict, Any
from groq import Groq
from app.config import (
    GROQ_API_KEY, 
    BEHAVIOUR_SUMMARIZE_MODEL, 
    BEHAVIOUR_REASON_MODEL,
    TEMPERATURE, 
    MAX_TOKENS
)


def load_prompt_template(prompt_name: str) -> str:
    """Load prompt template from file"""
    import os
    base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    with open(os.path.join(base_path, "prompts", f"{prompt_name}.txt"), "r") as f:
        return f.read()


def call_llm(prompt: str, model: str) -> str:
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


def analyze_behaviour(transcript: Dict[str, Any]) -> Dict[str, Any]:
    """
    Analyze conversation transcript to understand agent behavior.
    
    Two-step process:
    1. Qwen3-32B: Summarize the transcript (handles long transcripts)
    2. Kimi-K2: Reason about behavior from the compressed summary
    
    Args:
        transcript: Transcript object with conversation_id, messages, metadata
    
    Returns:
        Dictionary with conversation_flow, tool_usage_patterns, errors, successes, gaps
    """
    # Step 1: Summarize with Qwen3-32B
    summarize_template = load_prompt_template("behaviour_summarize_prompt")
    transcript_json = json.dumps(transcript, indent=2)
    summarize_prompt = summarize_template.format(transcript=transcript_json)
    
    summary_response = call_llm(summarize_prompt, model=BEHAVIOUR_SUMMARIZE_MODEL)
    summary = json.loads(summary_response)
    
    # Step 2: Reason with Kimi-K2
    reason_template = load_prompt_template("behaviour_analyser_prompt")
    reason_prompt = reason_template.format(summary=json.dumps(summary, indent=2))
    
    reason_response = call_llm(reason_prompt, model=BEHAVIOUR_REASON_MODEL)
    result = json.loads(reason_response)
    
    return {
        "conversation_flow": result.get("conversation_flow", []),
        "tool_usage_patterns": result.get("tool_usage_patterns", {}),
        "errors_encountered": result.get("errors_encountered", []),
        "success_indicators": result.get("success_indicators", []),
        "behavioral_gaps": result.get("behavioral_gaps", []),
        "detected_behaviors": result.get("detected_behaviors", [])
    }
