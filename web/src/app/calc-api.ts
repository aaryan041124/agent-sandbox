import { HttpClient } from '@angular/common/http';
import { Injectable, inject } from '@angular/core';
import { Observable, map } from 'rxjs';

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

/** Talks to the Python backend (api/app.py). */
@Injectable({ providedIn: 'root' })
export class CalcApi {
  private readonly http = inject(HttpClient);

  listFunctions(): Observable<CalcFunction[]> {
    return this.http.get<CalcFunction[]>('/api/functions');
  }

  calculate(name: string, args: Record<string, number>): Observable<number> {
    return this.http
      .post<CalculateResponse>(`/api/functions/${encodeURIComponent(name)}`, { args })
      .pipe(map((response) => response.result));
  }
}
