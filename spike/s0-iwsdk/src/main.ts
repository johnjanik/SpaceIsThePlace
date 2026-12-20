/* S0 compatibility spike: a minimal pinned IWSDK 1.1.0 scene.
   Content is a token of the atlas: five principle-colored pillars on a ring
   and an amber record orb. No mathematics lives here; see data/ for that. */
import { World } from '@iwsdk/core';
import {
  AmbientLight,
  CylinderGeometry,
  DirectionalLight,
  Mesh,
  MeshStandardMaterial,
  SphereGeometry,
} from 'three';

const PRINCIPLE_COLORS = [0x5b8dd9, 0xee6677, 0x53c47a, 0xccbb44, 0xc06bd4];

const container = document.getElementById('app') as HTMLDivElement;

World.create(container, {
  features: {
    grabbing: true,
    locomotion: false,
  },
}).then((world) => {
  const scene = world.scene;
  scene.add(new AmbientLight(0xffffff, 0.5));
  const sun = new DirectionalLight(0xffffff, 1.4);
  sun.position.set(2, 4, 1);
  scene.add(sun);

  PRINCIPLE_COLORS.forEach((color, i) => {
    const angle = (i / PRINCIPLE_COLORS.length) * Math.PI * 2;
    const pillar = new Mesh(
      new CylinderGeometry(0.05, 0.05, 0.6 + 0.12 * i),
      new MeshStandardMaterial({ color }),
    );
    pillar.position.set(Math.cos(angle) * 0.8, 1.0, Math.sin(angle) * 0.8 - 1.8);
    world.createTransformEntity(pillar);
  });

  const orb = new Mesh(
    new SphereGeometry(0.1, 32, 16),
    new MeshStandardMaterial({ color: 0xe8b25a, emissive: 0x442c08 }),
  );
  orb.position.set(0, 1.2, -1.8);
  world.createTransformEntity(orb);

  (window as unknown as { SPIKE: object }).SPIKE = {
    ready: true,
    hasXR: 'xr' in navigator,
    three: (world.renderer as unknown as { info?: object }).info !== undefined,
  };
});
