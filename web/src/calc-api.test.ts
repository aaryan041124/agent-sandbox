import { afterEach, describe, expect, it, vi } from 'vitest';

import { calculate, describeError, listFunctions } from './calc-api';

function json(body: unknown, status = 200): Response {
  return new Response(JSON.stringify(body), {
    status,
    headers: { 'Content-Type': 'application/json' },
  });
}

afterEach(() => vi.unstubAllGlobals());

describe('calc API client', () => {
  it('lists functions from GET /api/functions', async () => {
    const fetchMock = vi
      .fn()
      .mockResolvedValue(
        json([{ name: 'circle_area', group: 'Circle', description: 'd', params: [] }]),
      );
    vi.stubGlobal('fetch', fetchMock);

    const list = await listFunctions();

    expect(fetchMock).toHaveBeenCalledWith('/api/functions', undefined);
    expect(list[0].name).toBe('circle_area');
  });

  it('posts args to /api/functions/{name} and returns the result', async () => {
    const fetchMock = vi.fn().mockResolvedValue(json({ function: 'triangle_area', result: 6 }));
    vi.stubGlobal('fetch', fetchMock);

    expect(await calculate('triangle_area', { a: 3, b: 4, c: 5 })).toBe(6);

    const [url, init] = fetchMock.mock.calls[0];
    expect(url).toBe('/api/functions/triangle_area');
    expect(init.method).toBe('POST');
    expect(JSON.parse(init.body)).toEqual({ args: { a: 3, b: 4, c: 5 } });
  });

  it("maps the backend's detail to the error message", async () => {
    vi.stubGlobal(
      'fetch',
      vi.fn().mockResolvedValue(json({ detail: 'Cannot divide by zero' }, 400)),
    );
    const err = await calculate('divide', { a: 7, b: 0 }).catch((e) => e);
    expect(describeError(err)).toBe('Cannot divide by zero');
  });

  it('falls back to the status code when there is no detail', async () => {
    vi.stubGlobal('fetch', vi.fn().mockResolvedValue(json({ detail: [{ msg: 'x' }] }, 422)));
    expect(describeError(await listFunctions().catch((e) => e))).toBe(
      'The server returned an error (422).',
    );

    vi.stubGlobal('fetch', vi.fn().mockResolvedValue(new Response('oops', { status: 500 })));
    expect(describeError(await listFunctions().catch((e) => e))).toBe(
      'The server returned an error (500).',
    );
  });

  it('explains when the backend cannot be reached', async () => {
    vi.stubGlobal('fetch', vi.fn().mockRejectedValue(new TypeError('Failed to fetch')));
    expect(describeError(await listFunctions().catch((e) => e))).toBe(
      "Can't reach the backend. Is the API running on port 8000?",
    );
  });
});
