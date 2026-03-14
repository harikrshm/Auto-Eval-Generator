"use client";

import { useState } from "react";
import { GenerateEvalsRequest } from "../types";

interface InputFormProps {
  onSubmit: (data: GenerateEvalsRequest) => void;
  isLoading: boolean;
}

const sampleSystemPrompt = `You are a sales agent for Acme Corp. Your job is to help customers find products, provide pricing information, and convert interested buyers into scheduled demos. Always be polite and professional.`;

const sampleTools = [
  {
    type: "function",
    function: {
      name: "pricing_api",
      description: "Fetch the latest price of a product",
      parameters: {
        type: "object",
        properties: {
          product_id: {
            type: "string",
            description: "Unique product identifier",
          },
        },
        required: ["product_id"],
      },
    },
  },
  {
    type: "function",
    function: {
      name: "schedule_demo",
      description: "Schedule a demo appointment for interested customers",
      parameters: {
        type: "object",
        properties: {
          customer_name: { type: "string", description: "Customer's full name" },
          email: { type: "string", description: "Customer's email address" },
          preferred_date: { type: "string", description: "Preferred demo date" },
        },
        required: ["customer_name", "email"],
      },
    },
  },
];

const sampleTranscript = {
  conversation_id: "12345",
  messages: [
    { role: "user", content: "Hi, I'm interested in product A1. What's the price?" },
    { role: "assistant", content: "Let me check the pricing for you.", tool_calls: [{ tool_name: "pricing_api", arguments: { product_id: "A1" } }] },
    { role: "tool", tool_name: "pricing_api", output: { price: "$200" } },
    { role: "assistant", content: "The product costs $200." },
    { role: "user", content: "That sounds good! I'd like to learn more." },
    { role: "assistant", content: "Great! Would you like me to schedule a demo for you?" },
  ],
  metadata: {},
};

export default function InputForm({ onSubmit, isLoading }: InputFormProps) {
  const [systemPrompt, setSystemPrompt] = useState(sampleSystemPrompt);
  const [toolsJson, setToolsJson] = useState(JSON.stringify(sampleTools, null, 2));
  const [transcriptJson, setTranscriptJson] = useState(JSON.stringify(sampleTranscript, null, 2));
  const [jsonError, setJsonError] = useState<string | null>(null);

  const handleSubmit = () => {
    setJsonError(null);
    try {
      const tools = JSON.parse(toolsJson);
      const transcript = JSON.parse(transcriptJson);
      onSubmit({
        system_prompt: systemPrompt,
        tools,
        transcript,
      });
    } catch (e) {
      setJsonError("Invalid JSON in tools or transcript");
    }
  };

  const loadSampleData = () => {
    setSystemPrompt(sampleSystemPrompt);
    setToolsJson(JSON.stringify(sampleTools, null, 2));
    setTranscriptJson(JSON.stringify(sampleTranscript, null, 2));
  };

  const clearForm = () => {
    setSystemPrompt("");
    setToolsJson("[]");
    setTranscriptJson("{}");
    setJsonError(null);
  };

  return (
    <div className="space-y-6">
      <div>
        <label className="block text-sm font-medium mb-2">System Prompt</label>
        <textarea
          value={systemPrompt}
          onChange={(e) => setSystemPrompt(e.target.value)}
          className="w-full h-32 p-3 border rounded-lg bg-white dark:bg-gray-800"
          placeholder="Enter the system prompt for the AI agent..."
        />
      </div>

      <div>
        <label className="block text-sm font-medium mb-2">Tool Definitions (JSON)</label>
        <textarea
          value={toolsJson}
          onChange={(e) => {
            setToolsJson(e.target.value);
            setJsonError(null);
          }}
          className="w-full h-48 p-3 border rounded-lg font-mono text-sm bg-white dark:bg-gray-800"
          placeholder='[{"type": "function", "function": {...}}]'
        />
      </div>

      <div>
        <label className="block text-sm font-medium mb-2">Transcript (JSON)</label>
        <textarea
          value={transcriptJson}
          onChange={(e) => {
            setTranscriptJson(e.target.value);
            setJsonError(null);
          }}
          className="w-full h-48 p-3 border rounded-lg font-mono text-sm bg-white dark:bg-gray-800"
          placeholder='{"conversation_id": "...", "messages": [...]}'
        />
      </div>

      {jsonError && (
        <div className="text-red-500 text-sm">{jsonError}</div>
      )}

      <div className="flex gap-3">
        <button
          onClick={handleSubmit}
          disabled={isLoading}
          className="px-6 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700 disabled:opacity-50"
        >
          {isLoading ? "Generating..." : "Generate Rubrics"}
        </button>
        <button
          onClick={loadSampleData}
          disabled={isLoading}
          className="px-6 py-2 bg-gray-200 dark:bg-gray-700 rounded-lg hover:bg-gray-300"
        >
          Load Sample
        </button>
        <button
          onClick={clearForm}
          disabled={isLoading}
          className="px-6 py-2 bg-gray-200 dark:bg-gray-700 rounded-lg hover:bg-gray-300"
        >
          Clear
        </button>
      </div>
    </div>
  );
}
