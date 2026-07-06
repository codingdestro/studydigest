export interface StudyDigestItem {
  id: string;
  title: string;
  summary: string;
  source: string;
  sourceUrl?: string;
  createdAt: string;
  tags: string[];
}

export interface Digest {
  id: string;
  title: string;
  items: StudyDigestItem[];
  generatedAt: string;
  model: string;
}

export type Platform = "web" | "extension" | "api";
