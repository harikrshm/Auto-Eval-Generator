export interface ToolCall {
  tool_name: string;
  arguments: Record<string, unknown>;
}

export interface TranscriptMessage {
  role: "user" | "assistant" | "tool";
  content?: string;
  tool_calls?: ToolCall[];
  tool_name?: string;
  output?: Record<string, unknown>;
}

export interface Transcript {
  conversation_id: string;
  messages: TranscriptMessage[];
  metadata?: Record<string, unknown>;
}

export interface ToolFunctionParameters {
  type: string;
  properties: Record<string, unknown>;
  required: string[];
}

export interface ToolFunction {
  name: string;
  description: string;
  parameters: ToolFunctionParameters;
}

export interface ToolDefinition {
  type: string;
  function: ToolFunction;
}

export interface GenerateEvalsRequest {
  system_prompt: string;
  tools: ToolDefinition[];
  transcript: Transcript;
}

export interface Rubric {
  name: string;
  description: string;
  evaluation_criteria: string;
  examples_of_failure: string[];
  examples_of_success: string[];
}

export interface Metadata {
  agent_type: string;
  detected_behaviors: string[];
}

export interface GenerateEvalsResponse {
  rubrics: Rubric[];
  metadata: Metadata;
}
