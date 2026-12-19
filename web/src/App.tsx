import { useEffect, useMemo, useState, type FormEvent } from 'react';

import { calculate, describeError, listFunctions, type CalcFunction } from './calc-api';
import { formatResult, humanize } from './format';
import './App.css';

interface Group {
  name: string;
  functions: CalcFunction[];
}

function groupFunctions(functions: CalcFunction[]): Group[] {
  const groups: Group[] = [];
  for (const fn of functions) {
    let group = groups.find((g) => g.name === fn.group);
    if (!group) {
      group = { name: fn.group, functions: [] };
      groups.push(group);
    }
    group.functions.push(fn);
  }
  return groups;
}

export function App() {
  const [functions, setFunctions] = useState<CalcFunction[]>([]);
  const [loadError, setLoadError] = useState<string | null>(null);
  const [selectedName, setSelectedName] = useState<string | null>(null);
  const [values, setValues] = useState<Record<string, string>>({});
  const [result, setResult] = useState<string | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);

  useEffect(() => {
    let cancelled = false;
    listFunctions().then(
      (list) => {
        if (cancelled) return;
        setFunctions(list);
        if (list.length > 0) {
          setSelectedName(list[0].name);
        }
      },
      (err) => {
        if (!cancelled) setLoadError(describeError(err));
      },
    );
    return () => {
      cancelled = true;
    };
  }, []);

  const groups = useMemo(() => groupFunctions(functions), [functions]);
  const selected = functions.find((fn) => fn.name === selectedName) ?? null;
  const selectedGroup = groups.find((g) => g.name === selected?.group) ?? null;
  const canCalculate =
    !!selected && !busy && selected.params.every((p) => (values[p.name] ?? '').trim() !== '');

  function clearOutput() {
    setResult(null);
    setError(null);
  }

  function select(name: string) {
    if (name === selectedName) return;
    setSelectedName(name);
    setValues({});
    clearOutput();
  }

  function setValue(param: string, value: string) {
    setValues((current) => ({ ...current, [param]: value }));
    clearOutput();
  }

  function submit(event: FormEvent) {
    event.preventDefault();
    if (!selected || !canCalculate) return;
    const args: Record<string, number> = {};
    for (const param of selected.params) {
      const value = Number(values[param.name]);
      if (!Number.isFinite(value)) {
        setError(`${humanize(param.name)} must be a number`);
        return;
      }
      args[param.name] = value;
    }

    setBusy(true);
    clearOutput();
    calculate(selected.name, args).then(
      (value) => {
        setResult(formatResult(value));
        setBusy(false);
      },
      (err) => {
        setError(describeError(err));
        setBusy(false);
      },
    );
  }

  let body;
  if (loadError) {
    body = (
      <p className="alert error" role="alert">
        {loadError}
      </p>
    );
  } else if (groups.length === 0) {
    body = <p className="loading">Loading functions…</p>;
  } else {
    body = (
      <div className="layout">
        <nav className="groups" aria-label="Shapes">
          {groups.map((group) => {
            const active = group.name === selectedGroup?.name;
            return (
              <button
                key={group.name}
                type="button"
                className={active ? 'group active' : 'group'}
                aria-current={active ? 'true' : undefined}
                onClick={() => select(group.functions[0].name)}
              >
                {group.name}
              </button>
            );
          })}
        </nav>

        {selected && (
          <main className="card">
            <h2>{selectedGroup?.name}</h2>

            {(selectedGroup?.functions.length ?? 0) > 1 && (
              <div className="tabs" role="tablist" aria-label="Function">
                {selectedGroup!.functions.map((option) => {
                  const active = option.name === selected.name;
                  return (
                    <button
                      key={option.name}
                      type="button"
                      role="tab"
                      className={active ? 'tab active' : 'tab'}
                      aria-selected={active}
                      onClick={() => select(option.name)}
                    >
                      {humanize(option.name)}
                    </button>
                  );
                })}
              </div>
            )}

            <p className="description">
              <code>{selected.name}</code> — {selected.description}
            </p>

            <form onSubmit={submit}>
              <div className="fields">
                {selected.params.map((param) => (
                  <label key={param.name}>
                    <span>{humanize(param.name)}</span>
                    <input
                      type="number"
                      name={param.name}
                      step={param.type === 'int' ? 1 : 'any'}
                      value={values[param.name] ?? ''}
                      onChange={(event) => setValue(param.name, event.target.value)}
                    />
                  </label>
                ))}
              </div>
              <button type="submit" className="primary" disabled={!canCalculate}>
                {busy ? 'Calculating…' : 'Calculate'}
              </button>
            </form>

            {result !== null && (
              <p className="alert result" role="status">
                <span>Result</span>
                <strong>{result}</strong>
              </p>
            )}
            {error && (
              <p className="alert error" role="alert">
                {error}
              </p>
            )}
          </main>
        )}
      </div>
    );
  }

  return (
    <>
      <header className="top">
        <h1>Geometry calculator</h1>
        <p>
          Areas, perimeters, volumes and more, computed by the Python <code>calc</code> library.
        </p>
      </header>
      {body}
    </>
  );
}
