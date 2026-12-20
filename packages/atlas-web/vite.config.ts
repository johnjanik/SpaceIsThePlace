import { defineConfig } from 'vite';

/* The IWSDK dev plugin (HTTPS, IWER emulator, managed browser) is OPT-IN:
   set ATLAS_IWSDK_PLUGIN=1 when working on XR. Reasons recorded in ADR 0001:
   its embedded playwright-core refuses FreeBSD outright, and on macOS the
   plugin-served page failed to evaluate the app module in two browsers
   (root cause pending browser console data; revisit at S4). Flat dev over
   plain http on localhost is the uniform default and localhost remains a
   secure context. */
export default defineConfig(async () => {
  const plugins = [];
  const want = process.env.ATLAS_IWSDK_PLUGIN === '1' && process.platform !== 'freebsd';
  if (want) {
    try {
      const { iwsdkDev } = await import('@iwsdk/vite-plugin-dev');
      plugins.push(iwsdkDev({ emulator: { device: 'metaQuest3' } }));
      console.warn('[atlas-web] IWSDK dev plugin active: https://localhost:8082 with the IWER emulator');
    } catch (err) {
      console.warn('[atlas-web] IWSDK dev plugin unavailable: ' + (err as Error).message);
    }
  } else {
    console.warn('[atlas-web] flat dev at http://localhost:8082 (set ATLAS_IWSDK_PLUGIN=1 for the XR emulator/HTTPS path)');
  }
  return {
    define: { __ATLAS_BUILD__: JSON.stringify(new Date().toISOString()) },
    server: { port: 8082, fs: { allow: ['../..'] } },
    plugins,
    build: {
      rollupOptions: {
        output: {
          manualChunks(id: string) {
            if (id.includes('havok')) return 'physics';
            if (id.includes('super-three') || id.includes('/three/')) return 'three';
            return undefined;
          },
        },
      },
    },
  };
});
