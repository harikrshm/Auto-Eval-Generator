from typing import List
from pydantic import BaseModel, Field


class Rubric(BaseModel):
    """Evaluation rubric with behavioral checks"""
    name: str = Field(..., description="Name of the rubric (e.g., 'Pricing Tool Usage')")
    description: str = Field(..., description="Description of what this rubric tests")
    evaluation_criteria: str = Field(..., description="Specific criteria for evaluation")
    examples_of_failure: List[str] = Field(..., description="Examples of failing behavior")
    examples_of_success: List[str] = Field(..., description="Examples of successful behavior")


class Metadata(BaseModel):
    """Metadata about the generated rubrics"""
    agent_type: str = Field(..., description="Type of agent detected (e.g., 'sales', 'support')")
    detected_behaviors: List[str] = Field(..., description="List of detected behaviors from transcript")


class GenerateEvalsResponse(BaseModel):
    """Response body for evaluation generation"""
    rubrics: List[Rubric] = Field(..., description="List of 5 evaluation rubrics")
    metadata: Metadata = Field(..., description="Metadata about the generated rubrics")
