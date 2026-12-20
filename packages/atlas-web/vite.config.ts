import { defineConfig } from 'vite';

/* The IWSDK dev plugin (HTTPS, IWER emulator, managed browser) embeds
   playwright-core, which refuses some platforms outright (FreeBSD among
   them: "Unsupported platform"). The plugin is a development convenience,
   not a requirement: without it the dev server runs the ordinary flat 3D
   path over plain http on localhost, which the browser still treats as a
   secure context. Set ATLAS_NO_IWSDK_PLUGIN=1 to skip it anywhere. */
export default defineConfig(async () => {
  const plugins = [];
  const skip = process.platform === 'freebsd' || process.env.ATLAS_NO_IWSDK_PLUGIN === '1';
  if (!skip) {
    try {
      const { iwsdkDev } = await import('@iwsdk/vite-plugin-dev');
      plugins.push(iwsdkDev({ emulator: { device: 'metaQuest3' } }));
    } catch (err) {
      console.warn('[atlas-web] IWSDK dev plugin unavailable: ' + (err as Error).message);
    }
  } else {
    console.warn('[atlas-web] IWSDK dev plugin skipped (' + process.platform + '): flat dev at http://localhost:8082, no emulator/HTTPS');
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
