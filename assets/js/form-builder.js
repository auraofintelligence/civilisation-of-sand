const BUILDER_DEFINITIONS = [
  {
    "id": "entry-point",
    "title": "Entry Point Builder",
    "purpose": "Choose a doorway into the Civilisation of Sand without needing to accept the whole vision.",
    "filename": "entry-point",
    "fields": [
      {
        "name": "doorway",
        "label": "Chosen doorway",
        "type": "select",
        "options": [
          "Learning",
          "Making",
          "Mapping",
          "Care",
          "Story",
          "Resilience",
          "Materials",
          "AI and robotics"
        ]
      },
      {
        "name": "curiosity",
        "label": "What are you curious about?",
        "type": "textarea"
      },
      {
        "name": "first_step",
        "label": "Small first step",
        "type": "textarea"
      }
    ]
  },
  {
    "id": "scenario-room",
    "title": "Scenario Room Builder",
    "purpose": "Turn a great-filter threat into a calm design brief.",
    "filename": "scenario-room",
    "fields": [
      {
        "name": "scenario",
        "label": "Scenario or threat",
        "type": "text"
      },
      {
        "name": "needs",
        "label": "What people would need",
        "type": "textarea"
      },
      {
        "name": "dangerous_to_fake",
        "label": "What would be dangerous to fake?",
        "type": "textarea"
      }
    ]
  },
  {
    "id": "quest-sheet",
    "title": "Quest Sheet Builder",
    "purpose": "Prepare a small useful action with boundaries and next steps.",
    "filename": "quest-sheet",
    "fields": [
      {
        "name": "quest",
        "label": "Quest name",
        "type": "text"
      },
      {
        "name": "helpful_action",
        "label": "Helpful action",
        "type": "textarea"
      },
      {
        "name": "done_looks_like",
        "label": "Done looks like",
        "type": "textarea"
      }
    ]
  },
  {
    "id": "capability-level",
    "title": "Capability Level Builder",
    "purpose": "Map what someone can learn next without turning it into a rank.",
    "filename": "capability-level",
    "fields": [
      {
        "name": "current_stage",
        "label": "Current learning stage",
        "type": "select",
        "options": [
          "Notice",
          "Prepare",
          "Try",
          "Handoff",
          "Review"
        ]
      },
      {
        "name": "support_needed",
        "label": "Support needed",
        "type": "textarea"
      },
      {
        "name": "next_learning",
        "label": "Next thing to learn",
        "type": "textarea"
      }
    ]
  },
  {
    "id": "material-passport",
    "title": "Material Passport Builder",
    "purpose": "Describe a material, source, safe use, reuse path and unknowns.",
    "filename": "material-passport",
    "fields": [
      {
        "name": "material",
        "label": "Material",
        "type": "text"
      },
      {
        "name": "known_uses",
        "label": "Known safe uses",
        "type": "textarea"
      },
      {
        "name": "unknowns",
        "label": "Unknowns and safety limits",
        "type": "textarea"
      }
    ]
  },
  {
    "id": "resource-loop",
    "title": "Resource Loop Builder",
    "purpose": "Map an in-situ resource pathway from waste or local material to useful output.",
    "filename": "resource-loop",
    "fields": [
      {
        "name": "input",
        "label": "Input material or resource",
        "type": "text"
      },
      {
        "name": "pathway",
        "label": "Possible pathway",
        "type": "textarea"
      },
      {
        "name": "review_needed",
        "label": "Review needed",
        "type": "textarea"
      }
    ]
  },
  {
    "id": "maker-project",
    "title": "Maker Project Builder",
    "purpose": "Turn a repair or build idea into a practical brief.",
    "filename": "maker-project",
    "fields": [
      {
        "name": "project",
        "label": "Project idea",
        "type": "text"
      },
      {
        "name": "tools",
        "label": "Tools and materials",
        "type": "textarea"
      },
      {
        "name": "safety",
        "label": "Safety checks",
        "type": "textarea"
      }
    ]
  },
  {
    "id": "place-evidence",
    "title": "Place Evidence Builder",
    "purpose": "Capture photos, observations and official sources for a place.",
    "filename": "place-evidence",
    "fields": [
      {
        "name": "place",
        "label": "Place",
        "type": "text"
      },
      {
        "name": "observations",
        "label": "Observations",
        "type": "textarea"
      },
      {
        "name": "evidence",
        "label": "Photos, maps or source links",
        "type": "textarea"
      }
    ]
  },
  {
    "id": "open-data-ask",
    "title": "Open Data Ask Builder",
    "purpose": "Write a respectful request for public data or records.",
    "filename": "open-data-ask",
    "fields": [
      {
        "name": "data_needed",
        "label": "Data or record needed",
        "type": "textarea"
      },
      {
        "name": "public_benefit",
        "label": "Public benefit",
        "type": "textarea"
      },
      {
        "name": "recipient",
        "label": "Possible recipient",
        "type": "text"
      }
    ]
  },
  {
    "id": "ai-robotics-check",
    "title": "AI Robotics Check Builder",
    "purpose": "Decide where AI or robotics could help and what must stay human-reviewed.",
    "filename": "ai-robotics-check",
    "fields": [
      {
        "name": "task",
        "label": "Task or workflow",
        "type": "text"
      },
      {
        "name": "ai_help",
        "label": "Where AI or robotics could help",
        "type": "textarea"
      },
      {
        "name": "human_review",
        "label": "What must stay human-reviewed",
        "type": "textarea"
      }
    ]
  },
  {
    "id": "locus-of-control",
    "title": "Locus Of Control Builder",
    "purpose": "Sort ideas into control, influence and collective decision.",
    "filename": "locus-of-control",
    "fields": [
      {
        "name": "control",
        "label": "In our control",
        "type": "textarea"
      },
      {
        "name": "influence",
        "label": "In our influence",
        "type": "textarea"
      },
      {
        "name": "collective",
        "label": "Needs collective decision",
        "type": "textarea"
      }
    ]
  },
  {
    "id": "community-benefit",
    "title": "Community Benefit Builder",
    "purpose": "Map who benefits, who might be burdened and who needs a say.",
    "filename": "community-benefit",
    "fields": [
      {
        "name": "benefits",
        "label": "Who may benefit?",
        "type": "textarea"
      },
      {
        "name": "burdens",
        "label": "Who may carry burden?",
        "type": "textarea"
      },
      {
        "name": "needs_say",
        "label": "Who needs a say?",
        "type": "textarea"
      }
    ]
  },
  {
    "id": "risk-boundary",
    "title": "Risk Boundary Builder",
    "purpose": "Identify cultural, legal, safety, privacy, ecological and engineering boundaries.",
    "filename": "risk-boundary",
    "fields": [
      {
        "name": "risk",
        "label": "Risk or boundary",
        "type": "textarea"
      },
      {
        "name": "reviewer",
        "label": "Who should review?",
        "type": "textarea"
      },
      {
        "name": "stop_rule",
        "label": "Stop rule",
        "type": "textarea"
      }
    ]
  },
  {
    "id": "summit-bridge",
    "title": "Summit Bridge Builder",
    "purpose": "Prepare a public-safe note for a possible Brisbane summit review room.",
    "filename": "summit-bridge",
    "fields": [
      {
        "name": "room",
        "label": "Possible review room",
        "type": "text"
      },
      {
        "name": "contribution",
        "label": "What this could contribute",
        "type": "textarea"
      },
      {
        "name": "no_claims",
        "label": "Claims not being made",
        "type": "textarea"
      }
    ]
  },
  {
    "id": "university-question",
    "title": "University Question Builder",
    "purpose": "Turn a wild idea into a researchable question.",
    "filename": "university-question",
    "fields": [
      {
        "name": "wild_idea",
        "label": "Wild idea",
        "type": "textarea"
      },
      {
        "name": "research_question",
        "label": "Researchable question",
        "type": "textarea"
      },
      {
        "name": "method",
        "label": "Possible method or source",
        "type": "textarea"
      }
    ]
  },
  {
    "id": "ecosystem-handoff",
    "title": "Ecosystem Handoff Builder",
    "purpose": "Prepare notes for another agent, human organiser or future repo.",
    "filename": "ecosystem-handoff",
    "fields": [
      {
        "name": "handoff_to",
        "label": "Who or what is this for?",
        "type": "text"
      },
      {
        "name": "context",
        "label": "Context they need",
        "type": "textarea"
      },
      {
        "name": "next_work",
        "label": "Next work",
        "type": "textarea"
      }
    ]
  }
];

const BASE_FIELDS = [
  { name: 'title', label: 'Title', type: 'text', help: 'A clear title helps others find the note later.' },
  { name: 'creator', label: 'Creator or group', type: 'text', help: 'Use a public-safe name.' },
  { name: 'date', label: 'Date', type: 'date', help: 'When this note was prepared.' },
  { name: 'stage', label: 'Project stage', type: 'select', options: ['Idea', 'Draft', 'Needs review', 'Small test', 'Ready for handoff'], help: 'Keep the confidence level visible.' },
  { name: 'location', label: 'Location or context', type: 'text', help: 'Place, route, room, workshop or online context.' },
  { name: 'boundary', label: 'Public/private boundary', type: 'select', options: ['Public-safe', 'Private working note', 'Permission needed', 'Cultural review needed', 'Professional review needed'], help: 'Choose the safest current boundary.' },
  { name: 'permissions', label: 'Permissions needed', type: 'textarea', help: 'Who needs to review, consent or say no?' },
  { name: 'sources', label: 'Sources and evidence', type: 'textarea', help: 'Links, photos, notes, documents or people to check.' },
  { name: 'next_action', label: 'Next action', type: 'textarea', help: 'One useful next step.' }
];

function escapeHtml(value) {
  return String(value || '').replace(/[&<>"']/g, (char) => ({
    '&': '&amp;',
    '<': '&lt;',
    '>': '&gt;',
    '"': '&quot;',
    "'": '&#39;'
  }[char]));
}

function slugify(value) {
  return String(value || 'civilisation-of-sand-note')
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, '-')
    .replace(/^-+|-+$/g, '')
    .slice(0, 80) || 'civilisation-of-sand-note';
}

function fieldMarkup(field, value = '') {
  const id = `field-${field.name}`;
  const help = field.help ? `<span class="field-help">${escapeHtml(field.help)}</span>` : '';
  if (field.type === 'textarea') {
    return `<div class="field"><label for="${id}">${escapeHtml(field.label)}</label><textarea id="${id}" name="${field.name}">${escapeHtml(value)}</textarea>${help}</div>`;
  }
  if (field.type === 'select') {
    const options = (field.options || []).map((option) => `<option value="${escapeHtml(option)}" ${option === value ? 'selected' : ''}>${escapeHtml(option)}</option>`).join('');
    return `<div class="field"><label for="${id}">${escapeHtml(field.label)}</label><select id="${id}" name="${field.name}"><option value="">Choose...</option>${options}</select>${help}</div>`;
  }
  return `<div class="field"><label for="${id}">${escapeHtml(field.label)}</label><input id="${id}" name="${field.name}" type="${field.type || 'text'}" value="${escapeHtml(value)}">${help}</div>`;
}

function collect(form) {
  return Object.fromEntries(new FormData(form).entries());
}

function line(label, value) {
  return `- **${label}:** ${value && value.trim() ? value.trim() : 'TBC'}`;
}

function markdownFor(definition, data) {
  const title = data.title && data.title.trim() ? data.title.trim() : definition.title;
  const custom = definition.fields.map((field) => `### ${field.label}\n${(data[field.name] || 'TBC').trim() || 'TBC'}`).join('\n\n');
  return `# ${title}

Builder: ${definition.title}
Purpose: ${definition.purpose}

## Basic Details
${line('Creator or group', data.creator)}
${line('Date', data.date)}
${line('Project stage', data.stage)}
${line('Location or context', data.location)}
${line('Public/private boundary', data.boundary)}

## Builder Notes
${custom}

## Permissions Needed
${(data.permissions || 'TBC').trim() || 'TBC'}

## Sources And Evidence
${(data.sources || 'TBC').trim() || 'TBC'}

## Next Action
${(data.next_action || 'TBC').trim() || 'TBC'}

## Review Boundary
This is a draft Civilisation of Sand handoff. It does not claim approval, endorsement, legal advice, engineering advice, cultural authority, financial advice or safety clearance. Real decisions need the right people, proper review and community consent.
`;
}

function downloadFile(filename, content) {
  const blob = new Blob([content], { type: 'text/markdown;charset=utf-8' });
  const url = URL.createObjectURL(blob);
  const link = document.createElement('a');
  link.href = url;
  link.download = filename;
  document.body.appendChild(link);
  link.click();
  link.remove();
  URL.revokeObjectURL(url);
}

async function copyText(text) {
  if (navigator.clipboard && window.isSecureContext) {
    await navigator.clipboard.writeText(text);
    return;
  }
  const area = document.createElement('textarea');
  area.value = text;
  document.body.appendChild(area);
  area.select();
  document.execCommand('copy');
  area.remove();
}

function initBuilder() {
  const root = document.querySelector('[data-builder-root]');
  if (!root) return;
  const id = document.body.dataset.builderId;
  const definition = BUILDER_DEFINITIONS.find((item) => item.id === id);
  if (!definition) return;
  const form = root.querySelector('[data-builder-form]');
  const fields = [...BASE_FIELDS, ...definition.fields];
  const key = `cos-builder:${id}`;
  const saved = JSON.parse(localStorage.getItem(key) || '{}');
  const today = new Date().toISOString().slice(0, 10);
  if (!saved.date) saved.date = today;
  root.querySelector('[data-builder-fields]').innerHTML = fields.map((field) => fieldMarkup(field, saved[field.name] || '')).join('');
  const preview = root.querySelector('[data-markdown-preview]');
  const status = root.querySelector('[data-builder-status]');

  function update() {
    const data = collect(form);
    localStorage.setItem(key, JSON.stringify(data));
    preview.textContent = markdownFor(definition, data);
    status.textContent = 'Saved locally in this browser.';
  }

  form.addEventListener('input', update);
  form.addEventListener('change', update);
  root.querySelector('[data-copy-markdown]').addEventListener('click', async () => {
    await copyText(preview.textContent);
    status.textContent = 'Markdown copied.';
  });
  root.querySelector('[data-download-markdown]').addEventListener('click', () => {
    const data = collect(form);
    const name = `${definition.filename}-${slugify(data.title)}.md`;
    downloadFile(name, preview.textContent);
    status.textContent = 'Markdown downloaded.';
  });
  root.querySelector('[data-reset-builder]').addEventListener('click', () => {
    localStorage.removeItem(key);
    form.reset();
    const date = form.querySelector('[name="date"]');
    if (date) date.value = today;
    update();
  });
  update();
}

initBuilder();
