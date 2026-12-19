export interface CalcParam {
  name: string;
  type: 'int' | 'float';
}

export interface CalcFunction {
  name: string;
  group: string;
  description: string;
  params: CalcParam[];
}

interface CalculateResponse {
  function: string;
  result: number;
}

/** A failed request. `status` is 0 when the backend couldn't be reached at all. */
export class ApiError extends Error {
  constructor(
    readonly status: number,
    readonly detail: string | null,
  ) {
    super(detail ?? `HTTP ${status}`);
    this.name = 'ApiError';
  }
}

async function request<T>(url: string, init?: RequestInit): Promise<T> {
  let response: Response;
  try {
    response = await fetch(url, init);
  } catch {
    throw new ApiError(0, null);
  }
  if (!response.ok) {
    let detail: string | null = null;
    try {
      const body: unknown = await response.json();
      const value = (body as { detail?: unknown } | null)?.detail;
      if (typeof value === 'string') {
        detail = value;
      }
    } catch {
      // body wasn't JSON; fall back to the status code
    }
    throw new ApiError(response.status, detail);
  }
  return (await response.json()) as T;
}

/** Talks to the Python backend (api/app.py). */
export function listFunctions(): Promise<CalcFunction[]> {
  return request<CalcFunction[]>('/api/functions');
}

export async function calculate(name: string, args: Record<string, number>): Promise<number> {
  const response = await request<CalculateResponse>(`/api/functions/${encodeURIComponent(name)}`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ args }),
  });
  return response.result;
}

/** The message shown to the user for a failed request. */
export function describeError(err: unknown): string {
  const status = err instanceof ApiError ? err.status : 0;
  if (status === 0) {
    return "Can't reach the backend. Is the API running on port 8000?";
  }
  const detail = (err as ApiError).detail;
  if (typeof detail === 'string') {
    return detail;
  }
  return `The server returned an error (${status}).`;
}
