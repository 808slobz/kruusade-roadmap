export type Status = 'not-started' | 'in-progress' | 'done' | 'skip'

export interface IndexNode {
  id: string; track: string; label: string; note: string; kind: string
  optional: boolean; week: number | null; weeks: number[]; est: number; module: string | null
}
export interface TrackInfo { slug: string; name: string; folder?: string; layout: string | null; reference?: boolean }
export interface Index {
  generated: string; start: string; totalWeeks: number; hoursPerWeek: number
  tracks: TrackInfo[]; reference: TrackInfo[]; nodes: IndexNode[]
}

export interface LayoutNode {
  id: string; type: string; label: string | null
  x: number; y: number; w: number; h: number
  style: Record<string, any> | null
  links: { id: string; label: string; url?: string; href?: string }[] | null
  href: string | null
  legends?: { id: string; label: string; color: string }[] | null
  legend?: string | null; legendColor?: string | null; legendPos?: string | null
}
export interface LayoutEdge { id: string; source: string; target: string; sourceHandle: string; targetHandle: string; dashed: boolean }
export interface Layout {
  slug: string; title: string; description?: string
  nodes: LayoutNode[]; edges: LayoutEdge[]
  topics?: { id: string; label: string; title: string; description: string; resources: Resource[]; source: { page: string; file: string } }[]
}

export interface Resource { type: string; title: string; url: string }
export interface Note {
  path: string; raw: string
  fm: Record<string, any>
  title: string; summary: string; resources: Resource[]; myNotes: string
}

export interface AuditEntry {
  kind: 'youtube' | 'web'; status: string; cost: string
  videoId?: string; embedUrl?: string; embeddable?: boolean; ytTitle?: string; channel?: string; thumbnail?: string
  frameable?: boolean; finalUrl?: string | null; tracks?: string[]
}
export interface LibraryItem {
  track: string; phase: number; category: string; title: string; url: string; provider?: string; why?: string; cost?: string
  videoId?: string; embedUrl?: string; thumbnail?: string; length?: string; embeddable?: boolean; frameable?: boolean; status?: string
}
export interface Pick { title: string; url: string; source: string; nodeId?: string; videoId?: string; embedUrl?: string; cost?: string; length?: string; provider?: string }
export interface WeekPicks { week: number; phase: string; start: string; sprint: boolean; watch: Pick[]; read: Pick[]; practice: Pick[]; note: string }
export interface Replacement { oldUrl: string; reason: string; replacement: { title: string; url: string; type: string; provider?: string } }
export interface Project {
  name: string; phase: string; weeks: [number, number]; pitch: string; why?: string; design_angle?: string
  user_stories?: string[]; mvp?: string[]; stretch?: string[]; stack?: any; hosting?: any
  skills: string[]; skill_labels?: string[]; milestones: { week: number | null; goal: string; when?: string }[]
  definition_of_done?: string[]; references?: { title: string; url: string }[]; file?: string
}
