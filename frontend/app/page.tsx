"use client";

import { useState } from "react";
import InputForm from "./components/InputForm";
import RubricDisplay from "./components/RubricDisplay";
import { generateEvals } from "./lib/api";
import { GenerateEvalsRequest, GenerateEvalsResponse } from "./types";
import { Loader2, AlertCircle } from "lucide-react";

export default function Home() {
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [response, setResponse] = useState<GenerateEvalsResponse | null>(null);

  const handleSubmit = async (data: GenerateEvalsRequest) => {
    setIsLoading(true);
    setError(null);
    setResponse(null);

    try {
      const result = await generateEvals(data);
      setResponse(result);
    } catch (err) {
      if (err instanceof Error) {
        setError(err.message);
      } else {
        setError("An error occurred while generating rubrics");
      }
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-gray-50 dark:bg-gray-900 py-8 px-4">
      <div className="max-w-6xl mx-auto">
        <header className="text-center mb-8">
          <h1 className="text-3xl font-bold text-gray-900 dark:text-white mb-2">
            Auto-Evaluation Generator
          </h1>
          <p className="text-gray-600 dark:text-gray-300">
            Generate domain-specific evaluation rubrics for your voice AI agent
          </p>
        </header>

        <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
          <div className="bg-white dark:bg-gray-800 rounded-lg p-6 shadow-sm">
            <h2 className="text-xl font-semibold mb-4 dark:text-white">Input</h2>
            <InputForm onSubmit={handleSubmit} isLoading={isLoading} />
          </div>

          <div className="bg-white dark:bg-gray-800 rounded-lg p-6 shadow-sm">
            {isLoading && (
              <div className="flex items-center justify-center py-12">
                <Loader2 className="animate-spin mr-2" size={24} />
                <span>Generating rubrics...</span>
              </div>
            )}

            {error && (
              <div className="flex items-center gap-2 p-4 bg-red-50 dark:bg-red-900 rounded-lg text-red-600 dark:text-red-400">
                <AlertCircle size={20} />
                <span>{error}</span>
              </div>
            )}

            <RubricDisplay response={response} />
          </div>
        </div>

        <footer className="text-center mt-8 text-sm text-gray-500">
          <p>Auto-Evaluation Generator v1.0.0</p>
        </footer>
      </div>
    </div>
  );
}
