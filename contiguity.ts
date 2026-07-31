/**
 * Typed domain model + force configuration for the National Contiguity graph.
 * Pure TypeScript — no runtime dependency on D3.
 */

export interface CountryNode {
  id: string;
  code: string;
  index?: number;
  x?: number; y?: number;
  vx?: number; vy?: number;
  fx?: number | null;
  fy?: number | null;
}

export interface BorderLink {
  source: string | CountryNode;
  target: string | CountryNode;
  index?: number;
}

export interface ContiguityDataset {
  nodes: CountryNode[];
  links: BorderLink[];
}

export const FORCE_CONFIG = {
  linkDistance: 85,
  linkStrength: 0.6,
  chargeStrength: -280,
  collisionRadius: 22,
  alphaDecay: 0.0228,
  velocityDecay: 0.4,
} as const;

export const ZOOM_EXTENT: [number, number] = [0.25, 4];

export function nodeKey(n: CountryNode): string { … }
export function linkKey(l: BorderLink): string { … }
export function countDegrees(nodes, links): Map<string, number> { … }
