"use client";

import { useState } from "react";
import { GenerateEvalsResponse } from "../types";
import RubricCard from "./RubricCard";
import { Copy, Download, FileJson } from "lucide-react";

interface RubricDisplayProps {
  response: GenerateEvalsResponse | null;
}

export default function RubricDisplay({ response }: RubricDisplayProps) {
  const [copied, setCopied] = useState(false);

  if (!response) {
    return (
      <div className="text-center py-12 text-gray-500">
        <FileJson size={48} className="mx-auto mb-4 opacity-50" />
        <p>No rubrics generated yet. Fill in the form and click Generate.</p>
      </div>
    );
  }

  const handleCopy = async () => {
    await navigator.clipboard.writeText(JSON.stringify(response, null, 2));
    setCopied(true);
    setTimeout(() => setCopied(false), 2000);
  };

  const handleDownload = () => {
    const blob = new Blob([JSON.stringify(response, null, 2)], {
      type: "application/json",
    });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = "rubrics.json";
    a.click();
    URL.revokeObjectURL(url);
  };

  return (
    <div>
      <div className="flex justify-between items-center mb-4">
        <h2 className="text-xl font-semibold">Generated Rubrics</h2>
        <div className="flex gap-2">
          <button
            onClick={handleCopy}
            className="flex items-center gap-2 px-4 py-2 bg-gray-200 dark:bg-gray-700 rounded-lg hover:bg-gray-300"
          >
            <Copy size={16} />
            {copied ? "Copied!" : "Copy JSON"}
          </button>
          <button
            onClick={handleDownload}
            className="flex items-center gap-2 px-4 py-2 bg-gray-200 dark:bg-gray-700 rounded-lg hover:bg-gray-300"
          >
            <Download size={16} />
            Download
          </button>
        </div>
      </div>

      <div className="mb-4 p-3 bg-blue-50 dark:bg-blue-900 rounded-lg">
        <p className="text-sm">
          <span className="font-medium">Agent Type:</span> {response.metadata.agent_type}
        </p>
        <p className="text-sm">
          <span className="font-medium">Detected Behaviors:</span>{" "}
          {response.metadata.detected_behaviors.join(", ")}
        </p>
      </div>

      <div className="grid gap-4">
        {response.rubrics.map((rubric, idx) => (
          <RubricCard key={idx} rubric={rubric} />
        ))}
      </div>
    </div>
  );
}
