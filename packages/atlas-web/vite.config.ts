import { defineConfig } from 'vite';
import { iwsdkDev } from '@iwsdk/vite-plugin-dev';

export default defineConfig({
  server: { port: 8082, fs: { allow: ['../..'] } },
  plugins: [iwsdkDev({ emulator: { device: 'metaQuest3' } })],
  build: {
    rollupOptions: {
      output: {
        manualChunks(id) {
          if (id.includes('havok')) return 'physics';
          if (id.includes('super-three') || id.includes('/three/')) return 'three';
          return undefined;
        },
      },
    },
  },
});
