"use client";

import { Rubric } from "../types";
import { CheckCircle, XCircle } from "lucide-react";

interface RubricCardProps {
  rubric: Rubric;
}

export default function RubricCard({ rubric }: RubricCardProps) {
  return (
    <div className="border rounded-lg p-4 bg-white dark:bg-gray-800 shadow-sm">
      <h3 className="text-lg font-semibold mb-2">{rubric.name}</h3>
      <p className="text-gray-600 dark:text-gray-300 mb-3">{rubric.description}</p>
      
      <div className="mb-3">
        <span className="text-sm font-medium">Evaluation Criteria: </span>
        <span className="text-sm text-gray-700 dark:text-gray-300">
          {rubric.evaluation_criteria}
        </span>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-4 mt-4">
        <div>
          <div className="flex items-center gap-2 text-red-600 mb-2">
            <XCircle size={16} />
            <span className="text-sm font-medium">Examples of Failure</span>
          </div>
          <ul className="space-y-1">
            {rubric.examples_of_failure.map((example, idx) => (
              <li key={idx} className="text-sm text-red-600 dark:text-red-400">
                • {example}
              </li>
            ))}
          </ul>
        </div>

        <div>
          <div className="flex items-center gap-2 text-green-600 mb-2">
            <CheckCircle size={16} />
            <span className="text-sm font-medium">Examples of Success</span>
          </div>
          <ul className="space-y-1">
            {rubric.examples_of_success.map((example, idx) => (
              <li key={idx} className="text-sm text-green-600 dark:text-green-400">
                • {example}
              </li>
            ))}
          </ul>
        </div>
      </div>
    </div>
  );
}
