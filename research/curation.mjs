// Our curation on top of roadmap.sh. These show in notes as "alternative (our pick)": not scheduled, still on the map.
// roadmap.sh's own AI Engineer map has no legend, but several sections are vendor lists ("Popular Vector DBs (pick one)").
// We keep one sensible default per list and mark the rest optional.
export const OUR_ALTERNATIVES = {
  'ai-engineer': [
    // model providers: keep Anthropic Claude + OpenAI
    'Google Gemini', 'Meta Llama', 'Mistral', 'Cohere', 'Gemma', 'Qwen', 'DeepSeek', 'Google Gemini APi',
    // local runners / platforms: keep Ollama + Hugging Face Hub
    'LM Studio', 'OpenRouter', 'modus', 'DataHub', 'Atlan', 'PostHog', 'Transformers.js', 'Hugging Face Inference SDK',
    // embeddings providers: keep Open AI Embeddings API + Sentence Transformers
    'Jina', 'Gemini Embedding', 'Models on Hugging Face',
    // vector DBs (pick one): keep Chroma
    'Pinecone', 'Weaviate', 'FAISS', 'LanceDB', 'Qdrant', 'Supabase', 'MongoDB Atlas',
    // RAG frameworks: keep Using SDKs Directly + Langchain
    'Llama Index', 'Haystack', 'RAGFlow',
    // agent SDKs: keep Manual Implementation + Claude Agent SDK
    'OpenAI AgentKit & Agent SDK', 'Vertex AI Agent Builder', 'Google ADK',
    // multimodal frameworks
    'LangChain for Multimodal Apps', 'LlamaIndex for Multimodal Apps', 'NanoBanana API',
    // observability / evals: keep Langfuse + RAGAS
    'LangSmith', 'Helicone', 'Arize AI', 'DeepEval',
    // AI coding tools: keep Claude Code
    'Gemini', 'Codex', 'OpenCode', 'Grok Build', 'Replit',
  ],
};

// Hours per node kind. AI Engineer subtopics are mostly concept terms (Top-K, Temperature...), so 1 h.
export const SUBTOPIC_HOURS = { frontend: 1.5, backend: 1.5, 'ai-engineer': 1 };

// Learning order of main topics where the map has two columns (top-to-bottom would mix them).
// Taken from roadmap.sh's own arrows. Topics not listed slot in by vertical position.
export const SPINES = {
  frontend: [
    'Internet', 'HTML', 'CSS', 'JavaScript', 'Version Control', 'VCS Hosting', 'Package Managers',
    'CSS Frameworks', 'Learn a Framework', 'Learn the Basics', 'AI Assisted Coding', 'Prompting Techniques',
    'Agents', 'MCP', 'Skills', 'Implementing AI', 'Linters & Formatters', 'Module Bundlers', 'Auth Strategies',
    'Testing', 'Web APIs', 'Web Security', 'SSR', 'SSG', 'Type Checkers', 'Deployment', 'Design Systems',
    'Performance', 'Web Components', 'GraphQL', 'Accessibility', 'PWAs', 'Mobile Apps', 'Desktop Apps',
  ],
};

// Hour overrides for nodes that stand for a whole field (the map links them to their own deep-dive roadmaps).
export const EST_OVERRIDES = {
  frontend: { HTML: 8, CSS: 14, JavaScript: 24, 'Version Control ': 3, 'Learn a Framework': 2, 'Type Checkers': 6, React: 3 },
  backend: { 'Pick a Backend Language': 12, 'Relational Databases': 6, 'Learn about APIs': 4 },
};

// Parent fixes where the nearest-box guess is wrong (label -> parent topic label), per track.
export const PARENT_OVERRIDES = {
  frontend: { React: 'Learn a Framework', 'Vue.js': 'Learn a Framework', Angular: 'Learn a Framework', Svelte: 'Learn a Framework', 'Solid JS': 'Learn a Framework' },
  'ai-engineer': {
    'Using SDKs Directly': 'What are RAGs?', Langchain: 'What are RAGs?', 'Llama Index': 'What are RAGs?', Haystack: 'What are RAGs?', RAGFlow: 'What are RAGs?',
    'Claude Code': 'Development Tools', Gemini: 'Development Tools', Codex: 'Development Tools', OpenCode: 'Development Tools', 'Grok Build': 'Development Tools', Replit: 'Development Tools',
  },
};
// Phase 0 (Foundations) = Frontend from the start through this topic's group.
export const FOUNDATIONS_END = 'VCS Hosting';
