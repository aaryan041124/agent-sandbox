import { describe, expect, it } from 'vitest';

import { formatResult, humanize } from './format';

describe('humanize', () => {
  it('turns snake_case into a sentence-case label', () => {
    expect(humanize('side_length')).toBe('Side length');
    expect(humanize('regular_polygon_area')).toBe('Regular polygon area');
  });

  it('capitalises single words', () => {
    expect(humanize('radius')).toBe('Radius');
  });
});

describe('formatResult', () => {
  it('rounds to at most 6 decimals', () => {
    expect(formatResult(Math.PI)).toBe('3.141593');
  });

  it('shows whole numbers without decimals and with thousands separators', () => {
    expect(formatResult(6)).toBe('6');
    expect(formatResult(1234567)).toBe('1,234,567');
  });

  it('uses exponent notation for very large and very small values', () => {
    expect(formatResult(1.5e15)).toBe('1.500000e+15');
    expect(formatResult(2e-9)).toBe('2.000000e-9');
  });

  it('shows zero as 0', () => {
    expect(formatResult(0)).toBe('0');
  });
});
