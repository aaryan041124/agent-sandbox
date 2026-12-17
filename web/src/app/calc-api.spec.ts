import { provideHttpClient } from '@angular/common/http';
import { HttpTestingController, provideHttpClientTesting } from '@angular/common/http/testing';
import { TestBed } from '@angular/core/testing';
import { firstValueFrom } from 'rxjs';

import { CalcApi } from './calc-api';

describe('CalcApi', () => {
  let api: CalcApi;
  let http: HttpTestingController;

  beforeEach(() => {
    TestBed.configureTestingModule({
      providers: [provideHttpClient(), provideHttpClientTesting()],
    });
    api = TestBed.inject(CalcApi);
    http = TestBed.inject(HttpTestingController);
  });

  afterEach(() => http.verify());

  it('lists functions from GET /api/functions', async () => {
    const promise = firstValueFrom(api.listFunctions());
    const req = http.expectOne('/api/functions');
    expect(req.request.method).toBe('GET');
    req.flush([{ name: 'circle_area', group: 'Circle', description: 'd', params: [] }]);
    expect((await promise)[0].name).toBe('circle_area');
  });

  it('posts args to /api/functions/{name} and returns the result', async () => {
    const promise = firstValueFrom(api.calculate('triangle_area', { a: 3, b: 4, c: 5 }));
    const req = http.expectOne('/api/functions/triangle_area');
    expect(req.request.method).toBe('POST');
    expect(req.request.body).toEqual({ args: { a: 3, b: 4, c: 5 } });
    req.flush({ function: 'triangle_area', result: 6 });
    expect(await promise).toBe(6);
  });
});
