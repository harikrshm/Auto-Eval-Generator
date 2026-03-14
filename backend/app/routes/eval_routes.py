from typing import Dict, Any
from fastapi import APIRouter, HTTPException
from app.models.request import GenerateEvalsRequest
from app.models.response import GenerateEvalsResponse, Metadata
from app.services import context_parser, behaviour_analyser, rubric_generator

router = APIRouter()


@router.post("/generate-evals", response_model=GenerateEvalsResponse)
async def generate_evals(request: GenerateEvalsRequest) -> GenerateEvalsResponse:
    """
    Generate evaluation rubrics for a voice AI agent.
    
    Takes system prompt, tool definitions, and conversation transcript,
    then generates 5 domain-specific behavioral rubrics.
    """
    try:
        tools_dicts = [tool.model_dump() for tool in request.tools]
        
        context = context_parser.parse_context(
            system_prompt=request.system_prompt,
            tools=tools_dicts
        )
        
        transcript_dict = request.transcript.model_dump()
        behaviour = behaviour_analyser.analyze_behaviour(
            transcript=transcript_dict
        )
        
        rubrics = rubric_generator.generate_rubrics(
            context=context,
            behaviour=behaviour
        )
        
        metadata = rubric_generator.extract_metadata(
            context=context,
            behaviour=behaviour
        )
        
        return GenerateEvalsResponse(
            rubrics=rubrics,
            metadata=metadata
        )
    
    except ValueError as e:
        raise HTTPException(status_code=500, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")
