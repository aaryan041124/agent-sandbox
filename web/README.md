# web

React (TypeScript, built with Vite) frontend for the `calc` library. It calls the
Python API in `../api`; see the "Web app" section of the main README for how to
run both.

```bash
npm install
npm start          # dev server on http://localhost:4200, proxies /api to :8000
npm test           # runs the tests once (Vitest + Testing Library), no watch mode
npm run build      # type-checks, then builds into dist/
```

Layout:

```
index.html          # page shell (title "Geometry calculator")
vite.config.ts      # dev server, /api proxy to localhost:8000, test setup
src/
  main.tsx          # mounts <App />
  App.tsx           # the whole UI
  App.css           # layout styles
  styles.css        # CSS variables, font
  calc-api.ts       # fetch client for /api and error messages
  format.ts         # humanize() and formatResult()
  *.test.ts(x)      # tests
```

Needs Node 22.22.3+, 24.15+ or 26+.
