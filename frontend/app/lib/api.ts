import axios, { AxiosError } from "axios";
import { GenerateEvalsRequest, GenerateEvalsResponse } from "../types";

const BACKEND_URL = process.env.NEXT_PUBLIC_BACKEND_URL || "http://localhost:8000";

const api = axios.create({
  baseURL: BACKEND_URL,
  timeout: 60000,
  headers: {
    "Content-Type": "application/json",
  },
});

export async function generateEvals(
  data: GenerateEvalsRequest
): Promise<GenerateEvalsResponse> {
  try {
    const response = await api.post<GenerateEvalsResponse>(
      "/api/v1/generate-evals",
      data
    );
    return response.data;
  } catch (err) {
    const axiosErr = err as AxiosError<{ detail: Array<{ loc: string[]; msg: string }> | string }>;
    if (axiosErr.response?.status === 422) {
      const detail = axiosErr.response.data?.detail;
      if (Array.isArray(detail)) {
        const msg = detail.map(e => `${e.loc.slice(1).join('.')} — ${e.msg}`).join('\n');
        throw new Error(`Validation error:\n${msg}`);
      }
    }
    throw err;
  }
}
