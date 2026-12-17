import { provideHttpClient } from '@angular/common/http';
import { HttpTestingController, provideHttpClientTesting } from '@angular/common/http/testing';
import { ComponentFixture, TestBed } from '@angular/core/testing';

import { App } from './app';
import { CalcFunction } from './calc-api';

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

describe('App', () => {
  let fixture: ComponentFixture<App>;
  let http: HttpTestingController;
  let el: HTMLElement;

  async function render(): Promise<void> {
    fixture.detectChanges();
    await fixture.whenStable();
  }

  async function load(functions = FUNCTIONS): Promise<void> {
    http.expectOne('/api/functions').flush(functions);
    await render();
  }

  function buttons(selector: string): HTMLButtonElement[] {
    return Array.from(el.querySelectorAll<HTMLButtonElement>(selector));
  }

  function inputs(): HTMLInputElement[] {
    return Array.from(el.querySelectorAll<HTMLInputElement>('input'));
  }

  async function type(input: HTMLInputElement, value: string): Promise<void> {
    input.value = value;
    input.dispatchEvent(new Event('input'));
    await render();
  }

  function submit(): HTMLButtonElement {
    return el.querySelector<HTMLButtonElement>('button[type=submit]')!;
  }

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [App],
      providers: [provideHttpClient(), provideHttpClientTesting()],
    }).compileComponents();
    fixture = TestBed.createComponent(App);
    http = TestBed.inject(HttpTestingController);
    el = fixture.nativeElement;
    await render();
  });

  afterEach(() => http.verify());

  it('shows a loading message until the functions arrive', () => {
    expect(el.textContent).toContain('Loading functions');
    http.expectOne('/api/functions').flush(FUNCTIONS);
  });

  it('lists each group once and selects the first function', async () => {
    await load();
    expect(buttons('.group').map((b) => b.textContent!.trim())).toEqual([
      'Circle',
      'Rectangle',
      'Regular polygon',
    ]);
    expect(el.querySelector('h2')!.textContent).toBe('Circle');
    expect(buttons('.tab').map((b) => b.textContent!.trim())).toEqual([
      'Circle area',
      'Circle circumference',
    ]);
    expect(el.querySelector('.tab.active')!.textContent!.trim()).toBe('Circle area');
    expect(inputs().map((i) => i.name)).toEqual(['radius']);
  });

  it('shows one input per parameter when another shape is picked', async () => {
    await load();
    buttons('.group')[1].click();
    await render();
    expect(el.querySelector('h2')!.textContent).toBe('Rectangle');
    expect(buttons('.tab')).toHaveLength(0); // only one function in this group
    expect(inputs().map((i) => i.name)).toEqual(['width', 'height']);
  });

  it('uses whole-number steps for integer parameters', async () => {
    await load();
    buttons('.group')[2].click();
    await render();
    const [sides, sideLength] = inputs();
    expect(sides.getAttribute('step')).toBe('1');
    expect(sideLength.getAttribute('step')).toBe('any');
  });

  it('keeps Calculate disabled until every field is filled', async () => {
    await load();
    buttons('.group')[1].click();
    await render();
    expect(submit().disabled).toBe(true);
    await type(inputs()[0], '3');
    expect(submit().disabled).toBe(true);
    await type(inputs()[1], '4');
    expect(submit().disabled).toBe(false);
  });

  it('posts the inputs and shows the formatted result', async () => {
    await load();
    await type(inputs()[0], '2');
    submit().click();
    await render();

    const req = http.expectOne('/api/functions/circle_area');
    expect(req.request.body).toEqual({ args: { radius: 2 } });
    req.flush({ function: 'circle_area', result: 12.566370614359172 });
    await render();

    expect(el.querySelector('.result strong')!.textContent).toBe('12.566371');
    expect(el.querySelector('.error')).toBeNull();
  });

  it("shows the backend's error message for invalid input", async () => {
    await load();
    await type(inputs()[0], '-1');
    submit().click();
    await render();

    http
      .expectOne('/api/functions/circle_area')
      .flush(
        { detail: 'radius must be non-negative, got -1' },
        { status: 400, statusText: 'Bad Request' },
      );
    await render();

    expect(el.querySelector('.error')!.textContent).toContain(
      'radius must be non-negative, got -1',
    );
    expect(el.querySelector('.result')).toBeNull();
  });

  it('clears the result when an input changes or another function is picked', async () => {
    await load();
    await type(inputs()[0], '1');
    submit().click();
    await render();
    http.expectOne('/api/functions/circle_area').flush({ function: 'circle_area', result: 3.14 });
    await render();
    expect(el.querySelector('.result')).not.toBeNull();

    await type(inputs()[0], '2');
    expect(el.querySelector('.result')).toBeNull();

    buttons('.tab')[1].click();
    await render();
    expect(inputs()[0].value).toBe('');
  });

  it('explains when the backend cannot be reached', async () => {
    http.expectOne('/api/functions').error(new ProgressEvent('error'), { status: 0 });
    await render();
    expect(el.querySelector('.error')!.textContent).toContain("Can't reach the backend");
  });
});
