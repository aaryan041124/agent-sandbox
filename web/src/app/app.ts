import { HttpErrorResponse } from '@angular/common/http';
import { Component, computed, inject, signal } from '@angular/core';

import { CalcApi, CalcFunction } from './calc-api';
import { formatResult, humanize } from './format';

interface Group {
  name: string;
  functions: CalcFunction[];
}

@Component({
  selector: 'app-root',
  templateUrl: './app.html',
  styleUrl: './app.css',
})
export class App {
  private readonly api = inject(CalcApi);

  protected readonly humanize = humanize;

  protected readonly functions = signal<CalcFunction[]>([]);
  protected readonly loadError = signal<string | null>(null);
  protected readonly selectedName = signal<string | null>(null);
  protected readonly values = signal<Record<string, string>>({});
  protected readonly result = signal<string | null>(null);
  protected readonly error = signal<string | null>(null);
  protected readonly busy = signal(false);

  protected readonly groups = computed<Group[]>(() => {
    const groups: Group[] = [];
    for (const fn of this.functions()) {
      let group = groups.find((g) => g.name === fn.group);
      if (!group) {
        group = { name: fn.group, functions: [] };
        groups.push(group);
      }
      group.functions.push(fn);
    }
    return groups;
  });

  protected readonly selected = computed(
    () => this.functions().find((fn) => fn.name === this.selectedName()) ?? null,
  );

  protected readonly selectedGroup = computed(
    () => this.groups().find((g) => g.name === this.selected()?.group) ?? null,
  );

  protected readonly canCalculate = computed(() => {
    const fn = this.selected();
    const values = this.values();
    return !!fn && !this.busy() && fn.params.every((p) => (values[p.name] ?? '').trim() !== '');
  });

  constructor() {
    this.api.listFunctions().subscribe({
      next: (functions) => {
        this.functions.set(functions);
        if (functions.length > 0) {
          this.select(functions[0].name);
        }
      },
      error: (err: HttpErrorResponse) => this.loadError.set(describeError(err)),
    });
  }

  protected selectGroup(group: Group): void {
    this.select(group.functions[0].name);
  }

  protected select(name: string): void {
    if (name === this.selectedName()) {
      return;
    }
    this.selectedName.set(name);
    this.values.set({});
    this.clearOutput();
  }

  protected setValue(param: string, value: string): void {
    this.values.update((values) => ({ ...values, [param]: value }));
    this.clearOutput();
  }

  protected calculate(): void {
    const fn = this.selected();
    if (!fn || !this.canCalculate()) {
      return;
    }
    const args: Record<string, number> = {};
    for (const param of fn.params) {
      const value = Number(this.values()[param.name]);
      if (!Number.isFinite(value)) {
        this.error.set(`${humanize(param.name)} must be a number`);
        return;
      }
      args[param.name] = value;
    }

    this.busy.set(true);
    this.clearOutput();
    this.api.calculate(fn.name, args).subscribe({
      next: (result) => {
        this.result.set(formatResult(result));
        this.busy.set(false);
      },
      error: (err: HttpErrorResponse) => {
        this.error.set(describeError(err));
        this.busy.set(false);
      },
    });
  }

  private clearOutput(): void {
    this.result.set(null);
    this.error.set(null);
  }
}

function describeError(err: HttpErrorResponse): string {
  if (err.status === 0) {
    return "Can't reach the backend. Is the API running on port 8000?";
  }
  const detail = err.error?.detail;
  if (typeof detail === 'string') {
    return detail;
  }
  return `The server returned an error (${err.status}).`;
}
