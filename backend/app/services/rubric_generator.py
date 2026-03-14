import json
from typing import List, Dict, Any
from groq import Groq
from app.config import GROQ_API_KEY, RUBRIC_GENERATOR_MODEL, TEMPERATURE, MAX_TOKENS
from app.models.response import Rubric, Metadata


def load_prompt_template(prompt_name: str) -> str:
    """Load prompt template from file"""
    import os
    base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    with open(os.path.join(base_path, "prompts", f"{prompt_name}.txt"), "r") as f:
        return f.read()


def call_llm(prompt: str, model: str = RUBRIC_GENERATOR_MODEL) -> str:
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


def generate_rubrics(context: Dict[str, Any], behaviour: Dict[str, Any]) -> List[Rubric]:
    """
    Generate 5 domain-specific behavioral rubrics.
    
    Args:
        context: Output from context_parser
        behaviour: Output from behaviour_analyser
    
    Returns:
        List of 5 Rubric objects
    """
    prompt_template = load_prompt_template("rubric_generator_prompt")
    
    context_json = json.dumps(context, indent=2)
    behaviour_json = json.dumps(behaviour, indent=2)
    prompt = prompt_template.format(context=context_json, behaviour=behaviour_json)
    
    response = call_llm(prompt, model=RUBRIC_GENERATOR_MODEL)
    result = json.loads(response)
    
    rubrics_data = result.get("rubrics", [])
    
    if len(rubrics_data) != 5:
        raise ValueError(f"Expected 5 rubrics, got {len(rubrics_data)}")
    
    rubrics = []
    for r in rubrics_data:
        rubric = Rubric(
            name=r.get("name", ""),
            description=r.get("description", ""),
            evaluation_criteria=r.get("evaluation_criteria", ""),
            examples_of_failure=r.get("examples_of_failure", []),
            examples_of_success=r.get("examples_of_success", [])
        )
        rubrics.append(rubric)
    
    return rubrics


def extract_metadata(context: Dict[str, Any], behaviour: Dict[str, Any]) -> Metadata:
    """Extract metadata from context and behaviour analysis"""
    return Metadata(
        agent_type=context.get("agent_type", "unknown"),
        detected_behaviors=behaviour.get("detected_behaviors", [])
    )
