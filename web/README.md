# web

Angular frontend for the `calc` library. It calls the Python API in `../api`;
see the "Web app" section of the main README for how to run both.

```bash
npm install
npm start          # dev server on http://localhost:4200, proxies /api to :8000
npm test -- --watch=false
npm run build
```
