/** Turns an identifier like `side_length` or `circle_area` into `Side length` / `Circle area`. */
export function humanize(identifier: string): string {
  const words = identifier.replace(/_/g, ' ');
  return words.charAt(0).toUpperCase() + words.slice(1);
}

/** Shows up to 6 decimals, switching to exponent notation for very large or small values. */
export function formatResult(value: number): string {
  const magnitude = Math.abs(value);
  if (magnitude !== 0 && (magnitude >= 1e12 || magnitude < 1e-6)) {
    return value.toExponential(6);
  }
  return value.toLocaleString('en-US', { maximumFractionDigits: 6 });
}
