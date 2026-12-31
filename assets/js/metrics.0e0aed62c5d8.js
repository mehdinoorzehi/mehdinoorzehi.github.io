// Send timings only, once per visit. No cookies or visitor IDs.
(() => {
  if (!['mehdinoorzehi.ir', 'mehdinoorzehi.github.io'].includes(location.hostname)) return;
  const metrics = new URLSearchParams({site: location.hostname.endsWith('.ir') ? 'ir' : 'gh'});
  if (window.PerformanceObserver?.supportedEntryTypes.includes('largest-contentful-paint')) {
    new PerformanceObserver(list => {
      for (const entry of list.getEntries()) metrics.set('lcp', Math.round(entry.startTime));
    }).observe({type: 'largest-contentful-paint', buffered: true});
  }
  function report() {
    if (!document.hidden) return;
    document.removeEventListener('visibilitychange', report);
    const nav = performance.getEntriesByType('navigation')[0];
    if (!nav) return;
    metrics.set('ttfb', Math.round(nav.responseStart));
    metrics.set('load', Math.round(nav.loadEventEnd));
    fetch('https://mehdinoorzehi.ir/metrics?' + metrics, {
      method: 'POST', keepalive: true, credentials: 'omit', mode: 'no-cors',
      referrerPolicy: 'no-referrer', signal: AbortSignal.timeout(4000)
    }).catch(() => {});
  }
  document.addEventListener('visibilitychange', report);
})();
