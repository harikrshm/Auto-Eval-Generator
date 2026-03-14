import json
from typing import Optional, List, Dict, Any
from pydantic import BaseModel, Field, model_validator, ConfigDict


class ToolCallArguments(BaseModel):
    """Tool call arguments as key-value pairs"""
    pass


class ToolCall(BaseModel):
    """Tool call made by the assistant"""
    tool_name: str = Field(..., description="Name of the tool being called")
    arguments: Dict[str, Any] = Field(default_factory=dict, description="Arguments passed to the tool")

    @model_validator(mode='before')
    @classmethod
    def normalize_tool_call(cls, data):
        # OpenAI format: {"id": "...", "type": "function", "function": {"name": "...", "arguments": "..."}}
        if isinstance(data, dict) and 'function' in data:
            fn = data['function']
            args = fn.get('arguments', {})
            if isinstance(args, str):
                try:
                    args = json.loads(args)
                except Exception:
                    args = {}
            return {'tool_name': fn.get('name', ''), 'arguments': args}
        return data


class TranscriptMessage(BaseModel):
    """A single message in the transcript"""
    role: str = Field(..., description="Role: user, assistant, or tool")
    content: Optional[str] = Field(None, description="Message content")
    tool_calls: Optional[List[ToolCall]] = Field(default=None, description="Tool calls made by assistant")
    tool_name: Optional[str] = Field(None, description="Name of tool (for tool role messages)")
    output: Optional[Dict[str, Any]] = Field(None, description="Tool output (for tool role messages)")

    @model_validator(mode='before')
    @classmethod
    def normalize_tool_message(cls, data):
        # OpenAI tool response: {"role": "tool", "tool_call_id": "...", "content": "{...}"}
        if isinstance(data, dict) and data.get('role') == 'tool' and 'content' in data and 'output' not in data:
            content = data['content']
            try:
                output = json.loads(content) if isinstance(content, str) else content
            except Exception:
                output = {'raw': content}
            normalized = dict(data)
            normalized['output'] = output
            return normalized
        return data


class TranscriptMetadata(BaseModel):
    """Optional metadata about the transcript"""
    extra: Dict[str, Any] = Field(default_factory=dict)


class Transcript(BaseModel):
    """Conversation transcript with event-based schema"""
    model_config = ConfigDict(coerce_numbers_to_str=True)

    conversation_id: str = Field(..., description="Unique conversation identifier")
    messages: List[TranscriptMessage] = Field(..., description="List of messages in conversation")
    metadata: Optional[Dict[str, Any]] = Field(default_factory=dict, description="Optional metadata")


class ToolFunctionParameters(BaseModel):
    """JSON Schema parameters for tool function"""
    type: str = "object"
    properties: Dict[str, Any] = Field(default_factory=dict)
    required: List[str] = Field(default_factory=list)


class ToolFunction(BaseModel):
    """Function definition in OpenAI format"""
    name: str = Field(..., description="Name of the function")
    description: str = Field(..., description="Description of what the function does")
    parameters: ToolFunctionParameters = Field(..., description="JSON Schema for function parameters")


class ToolDefinition(BaseModel):
    """Tool definition in OpenAI format (type: function)"""
    type: str = Field(default="function", description="Tool type")
    function: ToolFunction = Field(..., description="Function definition")


class GenerateEvalsRequest(BaseModel):
    """Request body for generating evaluations"""
    system_prompt: str = Field(..., description="System prompt defining agent behavior")
    tools: List[ToolDefinition] = Field(default_factory=list, description="List of available tool definitions")
    transcript: Transcript = Field(..., description="Conversation transcript")
