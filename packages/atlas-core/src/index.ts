/* atlas-core: pure TypeScript over schema 0.1.0.
   No DOM, no Three.js, no WebXR, no IWSDK: enforced by tsconfig lib ES2022. */
export * from './types.js';
export { SCHEMA_VERSION, assembleAtlas } from './data.js';
export * from './frame.js';
export * from './queries.js';
export * from './evidence.js';
export * from './observation.js';
export * from './newform.js';
export * from './circuit.js';
export * from './inclusions.js';
export * from './square.js';
export * from './navigation.js';
export { validateAtlas, type ValidationResult } from './validate.js';
