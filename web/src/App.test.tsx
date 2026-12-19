import { render, screen, waitFor, within } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';

import { App } from './App';
import type { CalcFunction } from './calc-api';

const FUNCTIONS: CalcFunction[] = [
  {
    name: 'circle_area',
    group: 'Circle',
    description: 'Return the area of a circle: pi * r**2.',
    params: [{ name: 'radius', type: 'float' }],
  },
  {
    name: 'circle_circumference',
    group: 'Circle',
    description: 'Return the circumference of a circle: 2 * pi * r.',
    params: [{ name: 'radius', type: 'float' }],
  },
  {
    name: 'rectangle_area',
    group: 'Rectangle',
    description: 'Return the area of a rectangle: width * height.',
    params: [
      { name: 'width', type: 'float' },
      { name: 'height', type: 'float' },
    ],
  },
  {
    name: 'regular_polygon_area',
    group: 'Regular polygon',
    description: 'Return the area of a regular polygon.',
    params: [
      { name: 'sides', type: 'int' },
      { name: 'side_length', type: 'float' },
    ],
  },
];

function json(body: unknown, status = 200): Response {
  return new Response(JSON.stringify(body), {
    status,
    headers: { 'Content-Type': 'application/json' },
  });
}

type Handler = (url: string, init?: RequestInit) => Response | Promise<Response>;

let fetchMock: ReturnType<typeof vi.fn>;

function mockBackend(handler?: Handler) {
  fetchMock = vi.fn(async (url: string, init?: RequestInit) => {
    if (url === '/api/functions') return json(FUNCTIONS);
    if (handler) return handler(url, init);
    throw new Error(`unexpected request ${url}`);
  });
  vi.stubGlobal('fetch', fetchMock);
}

async function load() {
  const user = userEvent.setup();
  render(<App />);
  await screen.findByRole('navigation', { name: 'Shapes' });
  return user;
}

const inputs = () => screen.getAllByRole('spinbutton') as HTMLInputElement[];
const calculateButton = () => screen.getByRole('button', { name: /^Calculat/ });
const group = (name: string) => screen.getByRole('button', { name });

beforeEach(() => mockBackend());
afterEach(() => vi.unstubAllGlobals());

describe('App', () => {
  it('shows a loading message until the functions arrive', async () => {
    render(<App />);
    expect(screen.getByText(/Loading functions/)).toBeInTheDocument();
    await screen.findByRole('navigation', { name: 'Shapes' });
    expect(screen.queryByText(/Loading functions/)).toBeNull();
  });

  it('shows the page heading', async () => {
    await load();
    expect(screen.getByRole('heading', { level: 1 })).toHaveTextContent('Geometry calculator');
  });

  it('lists each group once and selects the first function', async () => {
    await load();
    const nav = screen.getByRole('navigation', { name: 'Shapes' });
    expect(
      within(nav)
        .getAllByRole('button')
        .map((b) => b.textContent),
    ).toEqual(['Circle', 'Rectangle', 'Regular polygon']);
    expect(group('Circle')).toHaveAttribute('aria-current', 'true');
    expect(group('Rectangle')).not.toHaveAttribute('aria-current');
    expect(screen.getByRole('heading', { level: 2 })).toHaveTextContent('Circle');
    expect(screen.getAllByRole('tab').map((t) => t.textContent)).toEqual([
      'Circle area',
      'Circle circumference',
    ]);
    expect(screen.getByRole('tab', { name: 'Circle area' })).toHaveAttribute(
      'aria-selected',
      'true',
    );
    expect(screen.getByText('circle_area').tagName).toBe('CODE');
    expect(inputs().map((i) => i.name)).toEqual(['radius']);
    expect(screen.getByLabelText('Radius')).toBe(inputs()[0]);
  });

  it('shows one input per parameter when another shape is picked', async () => {
    const user = await load();
    await user.click(group('Rectangle'));
    expect(screen.getByRole('heading', { level: 2 })).toHaveTextContent('Rectangle');
    expect(screen.queryAllByRole('tab')).toHaveLength(0); // only one function in this group
    expect(inputs().map((i) => i.name)).toEqual(['width', 'height']);
  });

  it('uses whole-number steps for integer parameters', async () => {
    const user = await load();
    await user.click(group('Regular polygon'));
    const [sides, sideLength] = inputs();
    expect(sides).toHaveAttribute('step', '1');
    expect(sideLength).toHaveAttribute('step', 'any');
  });

  it('keeps Calculate disabled until every field is filled', async () => {
    const user = await load();
    await user.click(group('Rectangle'));
    expect(calculateButton()).toBeDisabled();
    await user.type(inputs()[0], '3');
    expect(calculateButton()).toBeDisabled();
    await user.type(inputs()[1], '4');
    expect(calculateButton()).toBeEnabled();
  });

  it('posts the inputs and shows the formatted result', async () => {
    mockBackend(() => json({ function: 'circle_area', result: 12.566370614359172 }));
    const user = await load();
    await user.type(inputs()[0], '2');
    await user.click(calculateButton());

    expect(await screen.findByRole('status')).toHaveTextContent('Result12.566371');
    const [url, init] = fetchMock.mock.calls.at(-1)!;
    expect(url).toBe('/api/functions/circle_area');
    expect(JSON.parse(init.body)).toEqual({ args: { radius: 2 } });
    expect(screen.queryByRole('alert')).toBeNull();
  });

  it('is disabled and says "Calculating…" while a request is running', async () => {
    let finish!: (response: Response) => void;
    mockBackend(() => new Promise<Response>((resolve) => (finish = resolve)));
    const user = await load();
    await user.type(inputs()[0], '2');
    await user.click(calculateButton());

    expect(calculateButton()).toBeDisabled();
    expect(calculateButton()).toHaveTextContent('Calculating…');

    finish(json({ function: 'circle_area', result: 1 }));
    await screen.findByRole('status');
    expect(calculateButton()).toHaveTextContent('Calculate');
    expect(calculateButton()).toBeEnabled();
  });

  it("shows the backend's error message for invalid input", async () => {
    mockBackend(() => json({ detail: 'radius must be non-negative, got -1' }, 400));
    const user = await load();
    await user.type(inputs()[0], '-1');
    await user.click(calculateButton());

    expect(await screen.findByRole('alert')).toHaveTextContent(
      'radius must be non-negative, got -1',
    );
    expect(screen.queryByRole('status')).toBeNull();
  });

  it('clears the result when an input changes or another function is picked', async () => {
    mockBackend(() => json({ function: 'circle_area', result: 3.14 }));
    const user = await load();
    await user.type(inputs()[0], '1');
    await user.click(calculateButton());
    await screen.findByRole('status');

    await user.type(inputs()[0], '2');
    expect(screen.queryByRole('status')).toBeNull();

    await user.click(calculateButton());
    await screen.findByRole('status');
    await user.click(screen.getByRole('tab', { name: 'Circle circumference' }));
    expect(screen.queryByRole('status')).toBeNull();
    expect(inputs()[0].value).toBe('');
  });

  it('clears the error and inputs when another group is picked', async () => {
    mockBackend(() => json({ detail: 'nope' }, 400));
    const user = await load();
    await user.type(inputs()[0], '1');
    await user.click(calculateButton());
    await screen.findByRole('alert');

    await user.click(group('Rectangle'));
    expect(screen.queryByRole('alert')).toBeNull();
    expect(inputs().map((i) => i.value)).toEqual(['', '']);
  });

  it('explains when the backend cannot be reached for a calculation', async () => {
    mockBackend(() => {
      throw new TypeError('Failed to fetch');
    });
    const user = await load();
    await user.type(inputs()[0], '1');
    await user.click(calculateButton());
    expect(await screen.findByRole('alert')).toHaveTextContent("Can't reach the backend");
  });

  it('explains when the backend cannot be reached on load', async () => {
    vi.stubGlobal('fetch', vi.fn().mockRejectedValue(new TypeError('Failed to fetch')));
    render(<App />);
    await waitFor(() =>
      expect(screen.getByRole('alert')).toHaveTextContent(
        "Can't reach the backend. Is the API running on port 8000?",
      ),
    );
  });

  it('falls back to a generic message when the error has no detail', async () => {
    mockBackend(() => new Response('boom', { status: 500 }));
    const user = await load();
    await user.type(inputs()[0], '1');
    await user.click(calculateButton());
    expect(await screen.findByRole('alert')).toHaveTextContent(
      'The server returned an error (500).',
    );
  });
});
