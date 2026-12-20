import { defineConfig } from 'vite';
import { iwsdkDev } from '@iwsdk/vite-plugin-dev';

export default defineConfig({
  server: { port: 8081 },
  plugins: [
    iwsdkDev({
      emulator: { device: 'metaQuest3' },
    }),
  ],
});
