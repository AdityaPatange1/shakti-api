export interface Situation {
  situation_id: string;
  context: string;
  emotional_tone: string;
  constraints: string[];
  entities: string[];
  metadata: Record<string, unknown>;
}
