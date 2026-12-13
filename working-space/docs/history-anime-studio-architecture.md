# HistoryAnime Studio — Architecture & Technical Design

> **Document version:** 0.1.0  
> **Status:** Initial architecture proposal  
> **Purpose:** Product and engineering blueprint for an automated 2D anime-style historical video production pipeline.

---

## 1. Product Overview

HistoryAnime Studio turns a historical narration script into a reviewed, rendered vertical 2D anime-style video.

The target workflow is:

1. Submit a script.
2. Analyze the narrative and extract historical entities and claims.
3. Generate a scene-by-scene storyboard.
4. Create a per-video character bible and visual references.
5. Generate scene illustrations.
6. Generate narration audio and align it to the script.
7. Build a frame-accurate timeline.
8. Render the video.
9. Review, revise, and export the final MP4.

The system should automate most production work while preserving human approval at important checkpoints.

### 1.1 Initial output target

| Property | Initial target |
|---|---|
| Content | Historical explainers and narrated stories |
| Visual style | Full-colour 2D anime |
| Character consistency | Within one video |
| Aspect ratio | 9:16 |
| Resolution | 1080 × 1920 |
| Frame rate | 30 FPS |
| Duration | 8–10 minutes |
| Initial scene count | Approximately 50–80 visual scenes; determined by narrative beats, not a hard limit |
| Rendering | MP4, H.264 |
| Subtitle | Burned-in subtitle, with optional separate subtitle file |
| Animation | Static illustrations with camera movement, transitions, layered/parallax motion where available |
| Human involvement | Review storyboard, characters, images, and final preview; edit or regenerate individual scenes |

The first prototype should be much smaller: 60–90 seconds with approximately 8–12 scenes.

### 1.2 Product principles

- **Story-driven:** Every image must illustrate a meaningful narrative beat.
- **Historically responsible:** Claims and uncertain details must be traceable and must not be silently invented.
- **Consistent within a project:** Character appearance, costume, and art direction should remain stable throughout one video.
- **Audio-led timing:** Scene timing should follow the final narration audio, not arbitrary fixed durations.
- **Reviewable:** Users can approve, reject, edit, or regenerate individual assets.
- **Reproducible:** Store prompts, model identifiers, workflow versions, seeds, references, and generation settings.
- **Provider-independent:** AI providers must be replaceable through adapters.
- **Incremental:** A change to one scene should not force regeneration of the entire project.

---

## 2. High-Level Architecture

```text
                         HISTORY ANIME STUDIO
                    Dashboard / Project Management
                                  |
                                  v
                           Backend API
                                  |
                         Project Orchestrator
                                  |
             +--------------------+--------------------+
             |                    |                    |
             v                    v                    v
       Script Analyzer     Character Engine     Storyboard Engine
             |                    |                    |
             +--------------------+--------------------+
                                  |
                                  v
                           Human Review Gate
                                  |
                                  v
                           Image Generation
                         ComfyUI / Image APIs
                                  |
                                  v
                         Visual Quality Control
                                  |
                                  v
                           Human Review Gate
                                  |
                   +--------------+--------------+
                   |                             |
                   v                             v
             Audio Generation              Asset Storage
                   |
                   v
             Audio Alignment
                   |
                   v
             Timeline Builder
                   |
                   v
             Remotion Renderer
                   |
                   v
             FFmpeg Validation / Encoding
                   |
                   v
                Final MP4
```

### 2.1 Recommended technology stack

| Layer | Recommended technology | Responsibility |
|---|---|---|
| Main language | TypeScript | Shared application language |
| Backend | Node.js | API and orchestration |
| Dashboard | Next.js + React | Project and asset review |
| Video renderer | Remotion | Programmatic video composition |
| Image generation | ComfyUI | Local or hosted image workflows |
| Image provider fallback | Image-generation API adapter | Alternative generation/editing provider |
| TTS | ElevenLabs or OpenAI TTS | Narration generation |
| Audio alignment | WhisperX or equivalent aligner | Word/segment timestamps |
| Video processing | FFmpeg | Encoding, muxing, validation |
| Database | PostgreSQL | Project metadata and state |
| Queue | Redis + BullMQ | Background jobs and retries |
| Object storage | S3-compatible storage / MinIO | Images, audio, renders |
| Validation | Zod or JSON Schema | Runtime contract validation |
| Monorepo tooling | pnpm workspaces; Turborepo optional | Package and task management |

Use provider adapters so the application does not depend directly on one vendor's SDK.

---

## 3. Repository Structure

Recommended monorepo:

```text
history-anime-studio/
├── apps/
│   ├── web/                         # Next.js dashboard
│   ├── api/                         # Backend API
│   └── renderer/                    # Remotion compositions
│
├── packages/
│   ├── shared/                      # Shared types, enums, utilities
│   ├── schemas/                     # Project/storyboard/timeline schemas
│   ├── storyboard/                  # Scene segmentation and validation
│   ├── character-engine/            # Character bible and references
│   ├── prompt-engine/               # Prompt construction and templates
│   ├── timeline-engine/             # Audio-to-scene timing
│   ├── animation-presets/           # Camera and transition presets
│   ├── provider-adapters/            # LLM, image, and TTS adapters
│   └── asset-management/            # Storage abstraction and metadata
│
├── workers/
│   ├── script-worker/
│   ├── storyboard-worker/
│   ├── character-worker/
│   ├── image-worker/
│   ├── audio-worker/
│   ├── alignment-worker/
│   ├── qc-worker/
│   └── render-worker/
│
├── workflows/
│   └── comfyui/
│       ├── anime-character.json
│       ├── anime-scene.json
│       └── anime-scene-reference.json
│
├── configs/
│   ├── style-presets/
│   │   └── colored-anime.json
│   ├── render-presets/
│   │   └── vertical-1080x1920.json
│   └── providers.example.json
│
├── docs/
│   ├── architecture.md
│   ├── data-model.md
│   ├── provider-contracts.md
│   └── operations.md
│
├── tests/
│   ├── schemas/
│   ├── storyboard/
│   ├── timeline/
│   └── rendering/
│
├── infra/
│   ├── docker/
│   └── compose/
│
├── .env.example
├── package.json
├── pnpm-workspace.yaml
├── docker-compose.yml
└── README.md
```

Do not create every package immediately. Start with the smallest vertical slice and add packages as responsibilities become real.

---

## 4. Core Modules

### 4.1 Script Analyzer

**Input:** Original script, language, target duration, project style, optional historical sources.

**Responsibilities:**

1. Parse the script while preserving its original order and wording.
2. Identify narrative sections: introduction, context, events, conflict, consequences, conclusion.
3. Extract people, places, dates, organizations, objects, and historical claims.
4. Identify visual opportunities and narrative beats.
5. Mark uncertain or disputed historical details.
6. Produce structured analysis for the storyboard generator.

**Important constraints:**

- Do not rewrite or omit narration unless explicitly requested.
- Preserve source-script references for every generated scene.
- Separate documented facts from interpretation, legend, and uncertainty.
- Do not invent precise costumes, architecture, objects, or dates when evidence is missing.
- Flag claims that need human fact-checking.

Suggested output:

```json
{
  "analysis_version": "1.0",
  "sections": [
    {
      "section_id": "section_01",
      "title": "Historical background",
      "source_script_range": {
        "start": 0,
        "end": 420
      },
      "summary": "Introduces the political situation.",
      "visual_opportunities": ["visual_beat_001"]
    }
  ],
  "entities": {
    "characters": ["julius_caesar"],
    "locations": ["ancient_rome"],
    "events": ["caesar_assassination"]
  },
  "historical_claims": [
    {
      "claim_id": "claim_001",
      "claim": "The event took place in 44 BC.",
      "confidence": "high",
      "evidence": [],
      "review_required": false
    }
  ],
  "review_flags": []
}
```

The `source_script_range` format should be defined consistently in the implementation (character offsets, token offsets, or stable paragraph IDs). Stable paragraph IDs are preferable when scripts are edited.

### 4.2 Storyboard Engine

The storyboard engine converts the analyzed script into visual scenes.

A **scene** represents a visual beat, not necessarily a paragraph or sentence. One narration passage may require multiple scenes; one illustration may cover multiple narration sentences.

Each scene should define:

- Scene ID and order.
- Source narration segment(s).
- Visual description.
- Shot type and camera angle.
- Mood, lighting, and composition.
- Characters and environment.
- Historical constraints.
- Image-generation prompt inputs.
- Proposed motion and transition.
- Review status.

The engine should estimate scene count from the script's narrative density and the desired visual pacing. Do not enforce a fixed number of seconds per image.

### 4.3 Character Engine

Character consistency is required within each video, not across all future videos.

For every recurring character, create a project-scoped Character Bible:

- Character ID and display name.
- Historical identity and any fictionalized interpretation.
- Age appearance.
- Face, hair, eyes, build, and distinguishing features.
- Primary and alternate clothing.
- Accessories.
- Palette and visual style.
- Approved reference images.
- Prompt constraints.
- Approval and version status.

Recommended reference assets:

- Portrait/front view.
- Three-quarter view.
- Full body.
- Important costume details.
- Optional expression sheet.

Once approved, the Character Bible should be treated as locked. Scene prompts may change pose, expression, camera, lighting, and environment, but should not casually alter defining features or costume.

Potential ComfyUI techniques to evaluate:

- IP-Adapter for visual reference conditioning.
- FaceID where suitable and permitted.
- LoRA for characters that need stronger consistency after initial testing.
- ControlNet for pose, composition, or structural guidance.

Do not assume these techniques guarantee identity consistency. Add visual review and regeneration.

### 4.4 Prompt Engine

The prompt engine should construct prompts from structured inputs rather than asking the LLM to produce an unconstrained prompt from scratch each time.

Prompt inputs:

- Global art direction.
- Character Bible entries.
- Scene visual description.
- Historical period and location.
- Camera and composition.
- Mood and lighting.
- Required objects and costume.
- Negative constraints.
- Reference-image identifiers.

Store the final prompt and all generation parameters with the resulting asset.

Example prompt structure:

```text
GLOBAL STYLE:
Cinematic full-colour 2D anime illustration, coherent line art,
detailed painted background, dramatic but historically grounded lighting.

CHARACTER:
Use the approved Julius Caesar reference. Preserve facial structure,
short receding grey hair, age appearance, and approved Roman clothing.

SCENE:
Wide establishing view of the Roman Senate interior.

COMPOSITION:
Vertical 9:16 framing. Main architectural subject remains inside
the central safe area. Clear foreground, midground, and background.

HISTORICAL CONSTRAINTS:
Use the project's approved historical references. Do not add
anachronistic objects or modern elements.

AVOID:
Text, captions, watermarks, logos, extra fingers, malformed faces,
unrequested costume changes, inconsistent character features.
```

### 4.5 Image Generation Engine

Recommended primary integration: ComfyUI.

Typical flow:

1. Receive a validated scene-generation request.
2. Resolve the selected workflow and model.
3. Resolve approved character reference assets.
4. Submit workflow to ComfyUI.
5. Track execution through queue/status or WebSocket.
6. Retrieve output image.
7. Store the image and generation metadata.
8. Run automated QC.
9. Mark the asset for review or regeneration.

Use an `ImageProvider` interface so ComfyUI can later be replaced or supplemented.

Example contract:

```typescript
export interface ImageProvider {
  generate(
    request: ImageGenerationRequest
  ): Promise<ImageGenerationResult>;

  edit(
    request: ImageEditRequest
  ): Promise<ImageGenerationResult>;
}
```

Do not hard-code model names or workflow IDs in the storyboard package. Keep them in provider configuration.

### 4.6 Audio Engine

Audio generation and audio alignment are separate responsibilities.

**TTS stage:**

- Generate narration from the approved script.
- Preserve paragraph/sentence IDs.
- Store voice ID, model, settings, and provider metadata.
- Check duration and basic audio integrity.

**Alignment stage:**

- Align the approved transcript to the generated audio.
- Prefer forced alignment when the exact transcript is known.
- Produce word-level or segment-level timestamps.
- Check for missing or unusually long segments.
- Use the final audio duration as the source of truth for timeline construction.

Potential tools: ElevenLabs, OpenAI TTS, WhisperX, or equivalent providers. Verify current API features, pricing, and commercial-use terms before choosing.

### 4.7 Quality Control Engine

QC should be split into independent checks:

| QC category | Checks |
|---|---|
| Character | Face, hair, clothing, accessories, identity consistency |
| Visual | Scene matches narration, composition, artifacts, aspect ratio |
| Historical | Period plausibility, anachronisms, unsupported details |
| Audio | Duration, silence, clipping, missing or incorrect speech |
| Timeline | No gaps, overlaps, missing assets, invalid frame ranges |
| Render | Correct dimensions, FPS, codec, duration, audio stream |

Automated QC is a triage system, not proof of correctness. Important historical claims and ambiguous images require human review.

### 4.8 Timeline Engine

The timeline engine converts approved scenes and aligned audio into frame-accurate renderer instructions.

Responsibilities:

- Map narration segments to scene timing.
- Resolve scene start/end times.
- Convert seconds to frames.
- Ensure valid transitions and no unintended gaps.
- Place subtitles.
- Place music and sound effects.
- Apply camera motion presets.
- Produce renderer-independent timeline data.

At 30 FPS:

```text
frame = round(seconds * 30)
```

Use one consistent rounding policy throughout the application. Define whether scene intervals are inclusive or half-open; half-open intervals `[startFrame, endFrame)` are recommended.

### 4.9 Animation Renderer

Recommended renderer: Remotion.

Initial effects:

- Slow zoom in/out.
- Pan left/right/up/down.
- Static hold.
- Crossfade/dissolve.
- Hard cut.
- Flash/impact transition.
- Vignette or subtle atmospheric overlay.
- Subtitle and keyword emphasis.
- Narration, background music, and sound effects.

Later enhancement: 2.5D parallax using separately generated or segmented foreground, character, and background layers.

Do not require AI video generation in the initial product. The initial product is a narrated illustrated animation made from still images and code-driven motion.

### 4.10 Export and Validation

Use Remotion for composition/rendering and FFmpeg for encoding or post-processing where appropriate.

Validate:

- File exists and is readable.
- Video dimensions are correct.
- Frame rate is correct.
- Audio stream exists.
- Duration is within expected tolerance.
- No accidental black/silent sections.
- Codec and container meet export requirements.

Keep the original render and final encoded file separately when useful for debugging.

---

## 5. Data Contracts

All module boundaries must use validated, versioned contracts. Use Zod or JSON Schema and generate TypeScript types where practical.

Recommended primary documents:

1. `project.json`
2. `characters.json`
3. `storyboard.json`
4. `audio.json`
5. `timeline.json`
6. `render-manifest.json`

### 5.1 Project JSON example

```json
{
  "schema_version": "1.0",
  "project_id": "hist_001",
  "title": "The Fall of Julius Caesar",
  "language": "en",
  "format": {
    "aspect_ratio": "9:16",
    "width": 1080,
    "height": 1920,
    "fps": 30
  },
  "style": {
    "visual_style": "colored_anime",
    "art_direction": "cinematic_historical_anime",
    "color_palette": "warm_historical",
    "character_consistency": "within_video"
  },
  "target_duration_seconds": 600,
  "status": "script_analysis"
}
```

### 5.2 Character JSON example

```json
{
  "schema_version": "1.0",
  "project_id": "hist_001",
  "characters": [
    {
      "character_id": "julius_caesar",
      "name": "Julius Caesar",
      "historical_identity": true,
      "age_appearance": 55,
      "physical_features": {
        "hair": "short, receding grey hair",
        "eyes": "dark brown",
        "face": "mature Roman features"
      },
      "clothing": {
        "primary": "project-approved Roman clothing",
        "accessories": ["laurel wreath"]
      },
      "personality_visual_cues": [
        "confident posture",
        "authoritative expression"
      ],
      "reference_assets": {
        "portrait": "projects/hist_001/characters/julius_caesar/portrait.png",
        "three_quarter": "projects/hist_001/characters/julius_caesar/three_quarter.png",
        "full_body": "projects/hist_001/characters/julius_caesar/full_body.png"
      },
      "approved": true,
      "version": 1
    }
  ]
}
```

Historical appearance should be marked as evidence-based, interpretive, or uncertain. A visual design is not automatically a verified historical reconstruction.

### 5.3 Storyboard JSON example

```json
{
  "schema_version": "1.0",
  "project_id": "hist_001",
  "storyboard_version": 1,
  "scenes": [
    {
      "scene_id": "scene_001",
      "order": 1,
      "scene_type": "establishing_shot",
      "source_segments": ["paragraph_001", "sentence_001"],
      "narration": {
        "text": "In 44 BC, Rome was at the height of its power."
      },
      "visual": {
        "description": "A grand view of ancient Rome.",
        "shot_type": "wide_shot",
        "camera_angle": "high_angle",
        "mood": "majestic",
        "lighting": "warm_sunset",
        "composition_notes": "Keep the city skyline readable in vertical framing."
      },
      "characters": [],
      "environment": {
        "location_id": "ancient_rome",
        "period": "44_BC"
      },
      "historical_constraints": [
        "Use approved architectural references.",
        "Avoid anachronistic buildings and objects."
      ],
      "image": {
        "prompt": "Cinematic full-colour anime illustration of ancient Rome...",
        "status": "pending",
        "asset_id": null
      },
      "animation": {
        "effect": "slow_zoom_in",
        "intensity": 0.12,
        "transition_out": "crossfade"
      },
      "review": {
        "status": "pending",
        "notes": []
      }
    }
  ]
}
```

### 5.4 Audio JSON example

```json
{
  "schema_version": "1.0",
  "project_id": "hist_001",
  "narration": {
    "asset_id": "audio_narration_001",
    "file": "audio/narration.wav",
    "provider": "configured_tts_provider",
    "voice_id": "configured_voice",
    "duration_seconds": 598.5
  },
  "alignment": {
    "provider": "whisperx",
    "transcript_version": 1,
    "segments": [
      {
        "segment_id": "sentence_001",
        "text": "In 44 BC, Rome was at the height of its power.",
        "start_seconds": 0.0,
        "end_seconds": 7.8,
        "words": []
      }
    ]
  }
}
```

### 5.5 Timeline JSON example

```json
{
  "schema_version": "1.0",
  "project_id": "hist_001",
  "fps": 30,
  "duration_frames": 17955,
  "audio": {
    "narration": "audio/narration.wav",
    "music": "audio/music.wav"
  },
  "scenes": [
    {
      "scene_id": "scene_001",
      "start_frame": 0,
      "end_frame": 234,
      "asset_id": "image_scene_001",
      "motion": {
        "type": "zoom_in",
        "from_scale": 1.0,
        "to_scale": 1.12
      },
      "transition_out": {
        "type": "crossfade",
        "duration_frames": 12
      }
    }
  ],
  "subtitles": []
}
```

The examples are illustrative contracts, not complete production schemas. Add required fields, enums, constraints, IDs, and migration rules before implementation.

---

## 6. API and Provider Contracts

### 6.1 Internal API proposal

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/api/projects` | Create project |
| GET | `/api/projects/:id` | Get project |
| POST | `/api/projects/:id/script-analysis` | Start script analysis |
| POST | `/api/projects/:id/storyboard` | Generate storyboard |
| GET | `/api/projects/:id/storyboard` | Get storyboard |
| PATCH | `/api/projects/:id/scenes/:sceneId` | Edit a scene |
| POST | `/api/projects/:id/characters` | Create/update character |
| POST | `/api/projects/:id/scenes/:sceneId/generate-image` | Generate or regenerate image |
| POST | `/api/projects/:id/review` | Submit review decisions |
| POST | `/api/projects/:id/audio` | Generate narration |
| POST | `/api/projects/:id/alignment` | Align transcript |
| POST | `/api/projects/:id/render` | Start render |
| GET | `/api/jobs/:jobId` | Get job status |
| GET | `/api/projects/:id/exports` | List exports |

Use authentication, authorization, request validation, rate limits, and project ownership checks before exposing these endpoints beyond a local prototype.

### 6.2 Provider adapter principles

Create interfaces for:

- `LLMProvider`
- `ImageProvider`
- `TTSProvider`
- `AlignmentProvider`
- `StorageProvider`

Example image provider:

```typescript
export interface ImageProvider {
  generate(
    request: ImageGenerationRequest
  ): Promise<ImageGenerationResult>;

  edit(
    request: ImageEditRequest
  ): Promise<ImageGenerationResult>;
}
```

Provider-specific payloads should stay inside adapter implementations. Shared packages should only depend on provider-neutral request and result types.

### 6.3 ComfyUI integration

Typical integration:

1. Load a versioned workflow template.
2. Inject prompt, seed, model, dimensions, and reference inputs.
3. Submit the workflow to ComfyUI.
4. Track execution through its queue/status mechanisms.
5. Retrieve generated output.
6. Store the output and metadata.

Do not let an LLM write arbitrary ComfyUI workflow JSON and execute it without validation. Use approved workflow templates with explicitly allowed input fields.

### 6.4 Remotion integration

Renderer input should be a validated render manifest derived from the timeline.

The renderer should not call LLM, image-generation, or TTS APIs. It should render approved assets deterministically.

---

## 7. Job Orchestration and State Management

Use BullMQ with Redis for asynchronous tasks.

Suggested job types:

```text
script.analyze
storyboard.generate
character.reference.generate
image.generate
image.qc
audio.generate
audio.align
timeline.build
video.render
video.validate
```

Each job should include:

- `job_id`
- `project_id`
- `entity_id` (scene, character, or render ID)
- `input_version`
- `attempt`
- `idempotency_key`
- `created_at`

Suggested project states:

```text
draft
script_analysis
storyboard_review
character_review
image_generation
image_review
audio_generation
audio_alignment
timeline_build
rendering
render_review
completed
failed
cancelled
```

Suggested asset states:

```text
pending
queued
processing
generated
qc_pending
needs_review
approved
rejected
failed
superseded
```

### 7.1 Retry and recovery

- Retry transient network and provider errors with bounded exponential backoff.
- Do not retry invalid input indefinitely.
- Store provider error details without leaking API secrets.
- Make jobs idempotent.
- Persist completed assets before marking jobs successful.
- Allow an operator to retry a single failed scene.
- Avoid rerunning successful upstream jobs when downstream steps fail.

### 7.2 Concurrency

Concurrency must be provider- and resource-aware.

- Limit ComfyUI generation concurrency based on GPU memory and model requirements.
- Respect API rate limits.
- Separate CPU-heavy alignment/render tasks from GPU image tasks.
- Allow queued jobs to wait without occupying a worker process unnecessarily.
- Track per-provider cost and usage.

---

## 8. Asset Storage and Versioning

Use PostgreSQL for metadata and an S3-compatible object store for binary assets.

Suggested asset metadata:

```json
{
  "asset_id": "image_scene_001",
  "project_id": "hist_001",
  "asset_type": "scene_image",
  "storage_key": "projects/hist_001/scenes/scene_001/image_v1.png",
  "mime_type": "image/png",
  "width": 1024,
  "height": 1536,
  "content_hash": "sha256:...",
  "generation": {
    "provider": "comfyui",
    "model": "configured_model",
    "workflow_version": "anime_scene_v1",
    "seed": 123456,
    "prompt_version": 1,
    "reference_asset_ids": []
  },
  "created_at": "2026-01-01T00:00:00Z"
}
```

Rules:

- Never overwrite an approved asset silently.
- New generations create new asset versions.
- Store content hashes for deduplication and caching.
- Preserve the render manifest used for every export.
- Keep project data portable; avoid storing only provider-specific opaque identifiers.

### 8.1 Cache key

A generation cache key should include all meaningful inputs:

```text
hash(
  normalized_prompt +
  provider +
  model +
  workflow_version +
  seed +
  dimensions +
  generation_settings +
  reference_asset_hashes
)
```

If any relevant input changes, generate a new key.

---

## 9. Dashboard Requirements

The dashboard should provide four core areas.

### 9.1 Project Overview

- Project title and status.
- Script and target duration.
- Total scenes.
- Generated/approved/rejected images.
- Audio status.
- Render status.
- Estimated and actual provider usage/cost.

### 9.2 Storyboard Review

- Scene list and thumbnail grid.
- Narration text per scene.
- Visual description and prompt editor.
- Approve/reject controls.
- Regenerate image.
- Select an existing alternative.
- Edit scene duration or motion preset.
- Bulk approve scenes that pass QC.

### 9.3 Character Manager

- Character reference gallery.
- Character Bible editor.
- Lock/unlock approved design.
- Regenerate reference sheets.
- Show scenes using each character.

### 9.4 Video Preview

- Vertical preview.
- Playback and timeline navigation.
- Scene-level selection.
- Subtitle preview.
- Audio level checks.
- Render draft.
- Approve final export.

The dashboard should prioritize exceptions: scenes with failed generation, low QC confidence, historical uncertainty, or missing assets should be easy to find.

---

## 10. Animation Design

### 10.1 Initial motion presets

```text
static_hold
slow_zoom_in
slow_zoom_out
pan_left
pan_right
pan_up
pan_down
subtle_camera_drift
crossfade
hard_cut
flash_cut
impact_shake
```

Use restrained motion. Excessive zoom and transitions can make a narrated historical video feel like a slideshow template.

### 10.2 Safe composition

For vertical 9:16:

- Keep important faces and objects away from extreme edges.
- Reserve subtitle-safe space near the lower portion of the frame.
- Avoid placing essential visual information behind platform UI overlays.
- Crop or recompose images intentionally; do not blindly stretch them.

### 10.3 Parallax — later phase

For selected scenes, support layers:

- Background.
- Midground.
- Character.
- Foreground.

Move layers at different rates to create subtle depth. This should be an optional scene capability, not a requirement for every image.

---

## 11. Historical Accuracy and Editorial Safety

Historical content requires more than image similarity.

For each important claim, preserve:

- Claim text.
- Source or reference.
- Confidence or evidence status.
- Whether the claim is disputed.
- Human review decision.

For visual reconstruction, distinguish:

- Documented historical detail.
- Reasonable visual interpretation.
- Unknown or speculative detail.

Do not present invented dialogue, clothing details, exact facial appearance, or disputed events as established fact. If the script itself contains a questionable claim, flag it rather than silently reinforcing it through imagery.

The system should support a human editorial checkpoint before final rendering.

---

## 12. Testing and Observability

### 12.1 Tests

- Schema validation tests.
- Storyboard source-coverage tests.
- Timeline frame-boundary tests.
- Provider adapter contract tests.
- Retry/idempotency tests.
- Renderer snapshot tests.
- End-to-end test with a short sample script.

Important automated checks:

- Every narration segment is represented in the timeline.
- Every scene has an approved image before final render.
- Every referenced asset exists.
- Scene frame ranges are valid.
- No unintended timeline gaps or overlaps.
- Final render dimensions and FPS match project settings.

### 12.2 Observability

Track:

- Job duration and failure rate.
- Image generation latency.
- Regeneration rate per scene.
- Provider/API usage and cost.
- GPU utilization and memory where applicable.
- Render duration.
- Failed exports.
- Human rejection rate by scene type.

Use structured logs with `project_id`, `job_id`, and `scene_id`. Never log API keys or sensitive credentials.

---

## 13. Development Roadmap

Build a working vertical slice before implementing the entire platform.

### Phase 1 — Core Animation Engine

- Create the monorepo.
- Build a Remotion composition.
- Accept a simple JSON manifest.
- Render still images with camera movement.
- Add narration audio and subtitles.
- Add transitions.
- Export a 60–90 second MP4.

**Exit criterion:** A small JSON project with 8–12 images reliably renders to a playable vertical video.

### Phase 2 — Image Pipeline

- Integrate ComfyUI.
- Create versioned anime workflows.
- Add prompt templates.
- Add character reference inputs.
- Add generation queue and retries.
- Save generated assets and metadata.
- Add image review.

**Exit criterion:** The system can generate, store, review, and replace individual scene images.

### Phase 3 — Script and Storyboard Intelligence

- Add LLM provider adapter.
- Build script analysis.
- Extract entities and historical claims.
- Generate scene segmentation.
- Generate Character Bible.
- Generate storyboard JSON.
- Validate narration coverage and source traceability.

**Exit criterion:** A script can be transformed into an editable storyboard without losing or silently rewriting narration.

### Phase 4 — Audio and Full Pipeline

- Integrate TTS.
- Align transcript to audio.
- Build frame-accurate timeline.
- Connect all jobs through BullMQ.
- Add render validation.
- Add failure recovery.

**Exit criterion:** An approved storyboard can run through audio, timeline, render, and export with minimal manual intervention.

### Phase 5 — Production Dashboard and Scaling

- Project management.
- Character manager.
- Storyboard review.
- Video preview.
- Bulk approval.
- Version history.
- Cost tracking.
- Multi-project queue and monitoring.

**Exit criterion:** The system can be operated through the dashboard without manually editing project files.

---

## 14. Cost and Provider Strategy

Separate subscription costs from API and infrastructure costs.

A consumer subscription to an AI assistant does not automatically provide API usage for an application. The production pipeline should use API credentials and billing for the providers it integrates.

Recommended initial strategy:

- Use one strong LLM API for script analysis and storyboard generation.
- Use ComfyUI locally or on rented GPU infrastructure for image generation.
- Select one TTS provider and keep it behind an adapter.
- Use local/self-hosted PostgreSQL and Redis during development.
- Use object storage when asset volume grows.
- Measure cost per approved image and per finished video before scaling.

Do not commit to expensive subscriptions or GPU infrastructure until a short prototype establishes the actual throughput and visual quality.

---

## 15. GitHub Dependencies to Evaluate

These are candidate repositories and official project resources. Verify current maintenance, license, compatibility, and API behavior before adopting or pinning versions.

| Project | Role | Repository |
|---|---|---|
| Remotion | Programmatic video rendering | https://github.com/remotion-dev/remotion |
| ComfyUI | Node-based image generation workflows | https://github.com/Comfy-Org/ComfyUI |
| BullMQ | Background jobs and queues | https://github.com/taskforcesh/bullmq |
| WhisperX | Speech recognition and alignment | https://github.com/m-bain/whisperX |
| Motion Canvas | Optional advanced 2D animation | https://github.com/motion-canvas/motion-canvas |

Useful documentation:

- Remotion: https://www.remotion.dev/docs/
- ComfyUI: https://docs.comfy.org/
- BullMQ: https://docs.bullmq.io/
- WhisperX: https://github.com/m-bain/whisperX

Check each project's license and commercial-use conditions before using it in a monetized production system. In particular, Remotion has its own licensing terms; do not assume it is OSI-style open source.

---

## 16. Initial Implementation Backlog

Recommended order for the first development sprint:

1. Initialize `pnpm` monorepo with TypeScript.
2. Create shared project, scene, asset, and timeline types.
3. Add runtime validation with Zod.
4. Create a minimal Remotion renderer.
5. Define a render-manifest JSON fixture with 8–12 scenes.
6. Add image positioning and camera motion presets.
7. Add narration audio and subtitle support.
8. Render a 60–90 second sample.
9. Add automated checks for output dimensions, FPS, duration, and audio stream.
10. Only after this works, add ComfyUI integration.

### Definition of done for the first prototype

- [ ] A project can be represented entirely by validated JSON.
- [ ] Each scene can reference a local image asset.
- [ ] Scene timing is frame-accurate.
- [ ] At least three camera motion presets work.
- [ ] At least two transition types work.
- [ ] Narration audio is synchronized.
- [ ] Subtitles render correctly.
- [ ] A vertical MP4 is produced.
- [ ] A failed scene can be replaced without rebuilding the project data.
- [ ] The render can be reproduced from its manifest and asset versions.

---

## 17. Non-Goals for Version 1

Do not build these features until the core pipeline is reliable:

- AI-generated continuous video clips.
- Full character rigging or frame-by-frame animation.
- Automatic LoRA training for every character.
- Complex 2.5D parallax on every scene.
- Fully autonomous historical fact verification.
- Multi-user enterprise permissions.
- Mobile editing application.
- Automatic publishing to TikTok or other social platforms.

These features may be added later, but they should not delay the first reliable end-to-end video.

---

## 18. Final Architecture Decision

For Version 1, build a **data-driven, modular production pipeline**:

- TypeScript/Node.js for orchestration.
- Next.js for the review dashboard.
- PostgreSQL for metadata.
- Redis/BullMQ for background jobs.
- ComfyUI for image generation.
- A TTS provider behind an adapter.
- WhisperX or an equivalent aligner for timing.
- Remotion for deterministic video composition.
- FFmpeg for validation and encoding.
- S3-compatible storage for assets.

The first milestone is not a fully autonomous 10-minute video. It is a reliable 60–90 second video generated from structured data. Once that vertical slice works, extend the same architecture to full-length 8–10 minute productions.
