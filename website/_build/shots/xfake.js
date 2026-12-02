// A stand-in for Exciton's preload bridge, for the website's pictures only.
(() => {
  const C = window.__XCONF; if (!C) return;
  const cb = {}; window.__xcb = cb;
  const ok = (v) => Promise.resolve({ ok: true, value: v });
  const fixed = {
    info: () => Promise.resolve({ version: '0.1.0~dev19', host: C.host || 'quanta' }),
    look: () => Promise.resolve(C.look),
    setup: () => ok({ needed: false }),
    newConversation: () => ok('c1'),
    page: () => ok(C.page === undefined ? null : C.page),
    state: () => ok({ provider: 'ollama', label: 'Ollama', model: 'qwen3:4b', local: true, freeOnly: true, canThink: true }),
    chats: () => ok(C.chats || { sidebar: { projects: [], websites: [], loose: [], suggestion: null }, home: null }),
    ask: () => ok({ conversation: 'c1', generation: 1 }),
    hello: () => {},
  };
  window.exciton = new Proxy({}, { get: (_, k) => {
    if (k in fixed) return fixed[k];
    if (typeof k === 'string' && k.startsWith('on')) return (f) => { (cb[k] = cb[k] || []).push(f); };
    return () => ok(null);
  } });
  window.__xfire = (name, ...a) => (cb[name] || []).forEach((f) => f(...a));
})();
