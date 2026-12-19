// Custom "Web Design" track: curated roadmap.sh nodes (UX Design + Design System) + our own nodes.
// Order here = learning order. `from` picks a roadmap.sh node by exact label; `custom` is ours (no roadmap.sh source).

export const WEB_DESIGN_MODULES = [
  {
    name: 'Visual foundations',
    items: [
      { custom: 'Visual Hierarchy' },
      { custom: 'Gestalt Principles' },
      { custom: 'Layout and Grid Systems' },
      { from: 'design-system', label: 'Grid' },
      { from: 'design-system', label: 'Spaces' },
      { from: 'design-system', label: 'Typography' },
      { custom: 'Type Scale and Pairing' },
      { from: 'design-system', label: 'Readability' },
      { from: 'design-system', label: 'Color' },
      { from: 'design-system', label: 'Functional Colors' },
      { custom: 'Color Contrast and Accessibility' },
      { from: 'design-system', label: 'Dark Mode' },
      { from: 'design-system', label: 'Icons' },
    ],
  },
  {
    name: 'UX thinking',
    items: [
      { from: 'ux-design', label: 'Create User Personas' },
      { from: 'ux-design', label: 'User Stories' },
      { from: 'ux-design', label: 'Competitor Analysis' },
      { from: 'ux-design', label: 'Simple Flowchart' },
      { from: 'ux-design', label: 'Customer Experience Map by Mel Edwards' },
      { custom: 'Wireframing' },
      { from: 'ux-design', label: 'Figma' },
      { custom: 'Figma Auto Layout and Components' },
      { from: 'ux-design', label: 'Good Layout Rules' },
      { from: 'ux-design', label: 'In general, keep it short and simple' },
      { from: 'ux-design', label: 'Make it easy to understand and complete' },
      { from: 'ux-design', label: 'Call to Action' },
      { from: 'ux-design', label: 'Make it Clear, Where to Act' },
      { from: 'ux-design', label: 'Clear the Page of Distractions' },
      { from: 'ux-design', label: 'Avoid Choice Overload' },
      { from: 'ux-design', label: 'Avoid Cognitive Overhead' },
      { from: 'ux-design', label: 'Make UI Professional and Beautiful' },
      { from: 'ux-design', label: 'Deploy Social Proof' },
      { from: 'ux-design', label: 'Incremental A/B Testing' },
    ],
  },
  {
    name: 'Responsive and motion',
    items: [
      { custom: 'Responsive and Mobile-First Design' },
      { from: 'design-system', label: 'Breakpoints' },
      { custom: 'Motion and Micro-interactions' },
      { custom: 'Image and Asset Optimization' },
    ],
  },
  {
    name: 'Design systems',
    items: [
      { from: 'design-system', label: 'What is a Design System?' },
      { from: 'design-system', label: 'What is Atomic Design' },
      { from: 'design-system', label: 'Token' },
      { from: 'design-system', label: 'Design Principles' },
      { from: 'design-system', label: 'Tone of Voice' },
      { from: 'design-system', label: 'Microcopy Guidelines' },
      { from: 'design-system', label: 'Buttons' },
      { from: 'design-system', label: 'Cards' },
      { from: 'design-system', label: 'Forms' },
      { from: 'design-system', label: 'Performing a Visual Audit' },
      { from: 'design-system', label: 'Component Catalog' },
    ],
  },
  {
    name: 'Shipping',
    items: [
      { custom: 'Landing Page Patterns' },
      { custom: 'Design Handoff to Code' },
      { custom: 'Portfolio Case Studies' },
    ],
  },
];

// Our own nodes. Summaries are written for this vault (not from roadmap.sh).
export const CUSTOM_NODES = {
  'Visual Hierarchy': {
    description: 'Visual hierarchy is the order the eye reads a page. You control it with size, weight, colour, contrast, position and spacing. A page with good hierarchy makes the single most important thing obvious, then leads the reader to the next thing, and keeps everything else quiet. The quickest test is to squint at the screen or blur a screenshot: what you still see first is what the page is really saying.',
    resources: [
      { type: 'article', title: 'Visual Hierarchy in UX: Definition (NN/g)', url: 'https://www.nngroup.com/articles/visual-hierarchy-ux-definition/' },
      { type: 'article', title: 'Visual Hierarchy (Interaction Design Foundation)', url: 'https://ixdf.org/literature/topics/visual-hierarchy' },
      { type: 'book', title: 'Refactoring UI', url: 'https://refactoringui.com/' },
    ],
  },
  'Gestalt Principles': {
    description: 'Gestalt principles describe how people group what they see. Things close together read as related (proximity). Things that look alike read as the same kind of thing (similarity). A shared background or border makes a group (common region). The eye also fills in gaps (closure) and separates objects from their background (figure/ground). Most layout decisions, such as spacing inside a card versus between cards, come down to these principles.',
    resources: [
      { type: 'article', title: 'Gestalt Principles (Interaction Design Foundation)', url: 'https://ixdf.org/literature/topics/gestalt-principles' },
      { type: 'article', title: 'Law of Proximity (Laws of UX)', url: 'https://lawsofux.com/law-of-proximity/' },
      { type: 'official', title: 'Laws of UX', url: 'https://lawsofux.com/' },
    ],
  },
  'Layout and Grid Systems': {
    description: 'A grid is a set of columns, gutters and margins that every element lines up to. A 12-column grid divides cleanly into halves, thirds and quarters, which is why it is the web default. You design the grid first and place content on it, rather than nudging things by eye. In code, CSS Grid handles page structure and Flexbox handles items in a row or column.',
    resources: [
      { type: 'article', title: 'A Complete Guide to CSS Grid (CSS-Tricks)', url: 'https://css-tricks.com/complete-guide-css-grid-layout/' },
      { type: 'official', title: 'CSS grid layout (MDN)', url: 'https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Grid_layout' },
      { type: 'book', title: 'Every Layout', url: 'https://every-layout.dev/' },
    ],
  },
  'Type Scale and Pairing': {
    description: 'A type scale is a short, fixed set of font sizes built from one ratio (for example 1.25), so headings and body text relate to each other instead of being picked at random. Keep body lines to about 45–75 characters and give them a line height of about 1.5. Pairing means choosing a display face for character and a text face for reading, like Cormorant (display) with Outfit (text) in the Kruusade style.',
    resources: [
      { type: 'book', title: "Butterick's Practical Typography", url: 'https://practicaltypography.com/' },
      { type: 'official', title: 'Typescale (type scale generator)', url: 'https://typescale.com/' },
      { type: 'official', title: 'Google Fonts Knowledge', url: 'https://fonts.google.com/knowledge' },
    ],
  },
  'Color Contrast and Accessibility': {
    description: 'WCAG 2.2 level AA asks for a contrast ratio of at least 4.5:1 for body text, and 3:1 for large text and for UI parts such as borders and icons. Never use colour as the only signal: pair it with an icon, a label or a pattern. Dark, glassy designs like Kruusade fail most often on grey-on-grey text and on text over busy backgrounds, so check those specifically.',
    resources: [
      { type: 'official', title: 'Understanding Contrast (Minimum), WCAG 2.2 (W3C)', url: 'https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html' },
      { type: 'official', title: 'WebAIM Contrast Checker', url: 'https://webaim.org/resources/contrastchecker/' },
      { type: 'official', title: 'OKLCH Color Picker', url: 'https://oklch.com/' },
    ],
  },
  Wireframing: {
    description: 'A wireframe is a low-detail sketch of a screen: grey boxes, real headings and placeholder content. It settles layout, priority and flow before colour and style come in. Wireframes are cheap to throw away, which is the point: make three rough versions, pick one, and only then move to high-fidelity design.',
    resources: [
      { type: 'article', title: 'Wireframing (Interaction Design Foundation)', url: 'https://ixdf.org/literature/topics/wireframe' },
      { type: 'official', title: 'Balsamiq: wireframing academy', url: 'https://balsamiq.com/learn/' },
    ],
  },
  'Figma Auto Layout and Components': {
    description: 'Auto Layout makes Figma frames behave like Flexbox: direction, gap, padding, and hug or fill sizing. Components and variants let you design a button once and reuse it everywhere, and variables hold your colours and spacing as tokens. Building with these from the start makes designs responsive and makes the hand-off to code almost one-to-one.',
    resources: [
      { type: 'official', title: 'Guide to auto layout (Figma Help)', url: 'https://help.figma.com/hc/en-us/articles/360040451373-Guide-to-auto-layout-in-Figma' },
      { type: 'official', title: 'Guide to components in Figma (Figma Help)', url: 'https://help.figma.com/hc/en-us/articles/360038662654-Guide-to-components-in-Figma' },
      { type: 'video', title: 'Figma (official YouTube channel)', url: 'https://www.youtube.com/@Figma' },
    ],
  },
  'Responsive and Mobile-First Design': {
    description: 'Mobile-first means designing for the smallest screen first, then adding layout as space allows. That forces you to decide what matters most. Use fluid units (%, rem, clamp()) and let content decide where breakpoints go, rather than designing for particular devices. Container queries let a component adapt to its own box instead of the whole viewport.',
    resources: [
      { type: 'course', title: 'Learn Responsive Design (web.dev)', url: 'https://web.dev/learn/design' },
      { type: 'official', title: 'Responsive web design (MDN)', url: 'https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/CSS_layout/Responsive_Design' },
      { type: 'official', title: 'Utopia (fluid type and space calculator)', url: 'https://utopia.fyi/' },
    ],
  },
  'Motion and Micro-interactions': {
    description: 'Motion should explain something: where an element came from, what changed, or that an action worked. Keep UI transitions short (about 150–300 ms), ease them out, and animate transform and opacity rather than layout properties. Always respect prefers-reduced-motion. Micro-interactions are the small responses to a single action, like a button press, a toggle or a saved tick.',
    resources: [
      { type: 'official', title: 'prefers-reduced-motion (MDN)', url: 'https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/prefers-reduced-motion' },
      { type: 'course', title: 'Animations (web.dev Learn CSS)', url: 'https://web.dev/learn/css/animations' },
      { type: 'official', title: 'Motion (Material Design 3)', url: 'https://m3.material.io/styles/motion/overview/how-it-works' },
    ],
  },
  'Image and Asset Optimization': {
    description: 'Images are usually the heaviest part of a page. Serve modern formats (AVIF and WebP), give the browser sizes to choose from with srcset and sizes, lazy-load anything below the fold, and always set width and height so the layout does not jump. Use SVG for icons and logos. A full-screen background like the ocean photo should be compressed hard and dimmed in CSS.',
    resources: [
      { type: 'course', title: 'Learn Images (web.dev)', url: 'https://web.dev/learn/images' },
      { type: 'official', title: 'Squoosh (image compressor)', url: 'https://squoosh.app/' },
    ],
  },
  'Landing Page Patterns': {
    description: 'Most landing pages follow the same arc. A hero states one clear promise and one primary action. Proof follows (logos, results, testimonials), then the detail that answers objections, and a repeat of the call to action at the end. Readers scan in F and Z shapes, so headings and the first words of each line carry most of the weight. Collect references and study why they work before designing your own.',
    resources: [
      { type: 'article', title: 'F-Shaped Pattern of Reading on the Web (NN/g)', url: 'https://www.nngroup.com/articles/f-shaped-pattern-reading-web-content/' },
      { type: 'official', title: 'Land-book (landing page gallery)', url: 'https://land-book.com/' },
    ],
  },
  'Design Handoff to Code': {
    description: 'Hand-off goes smoothly when design and code share the same vocabulary. Name tokens the same in both places (colour, spacing, radius, type) and export them as CSS custom properties. Build Figma components that match code components one-to-one, and write down states (hover, focus, disabled, error), not only the default. Figma Dev Mode shows measurements and code snippets.',
    resources: [
      { type: 'official', title: 'Guide to Dev Mode (Figma Help)', url: 'https://help.figma.com/hc/en-us/articles/15023124644247-Guide-to-Dev-Mode-in-Figma' },
      { type: 'official', title: 'Using CSS custom properties (MDN)', url: 'https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Cascading_variables/Using_custom_properties' },
      { type: 'opensource', title: 'Style Dictionary (design tokens to code)', url: 'https://styledictionary.com/' },
    ],
  },
  'Portfolio Case Studies': {
    description: 'A case study tells the story of one project: the problem, your role, the constraints, the options you weighed, what you chose and why, and what happened. Show process (sketches, wireframes, rejected versions) as well as the polished result. Two or three strong case studies beat ten thumbnails.',
    resources: [
      { type: 'article', title: 'UX Design Portfolios (NN/g)', url: 'https://www.nngroup.com/articles/ux-design-portfolios/' },
      { type: 'official', title: 'Bestfolios (portfolio gallery)', url: 'https://www.bestfolios.com/' },
    ],
  },
};
