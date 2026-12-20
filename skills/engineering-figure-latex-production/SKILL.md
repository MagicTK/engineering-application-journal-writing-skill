---
name: engineering-figure-latex-production
description: Plan, create, revise, and verify scientific figures, tables, LaTeX layouts, compiled PDFs, and author-ready Overleaf packages for engineering-application journal papers. Use when visual evidence, float placement, table readability, page composition, build integrity, project organization, or final editable delivery is the main task. Do not use to invent result-dependent plots or to change protected manuscript layout during language-only revision. Use this canonical version for English-language requests; use the -zh mirror for Chinese-language requests.
---

# Engineering Figure And LaTeX Production

[中文执行版](../../skills-zh/engineering-figure-latex-production-zh/SKILL.md)

Suite version: `4.5.1`

Use the [worked example and figure-order checks](../../references/from-method-to-findings.md). Trace each declaration to its compiled number, first substantive mention, corresponding section and actual page. Introduce a motivation diagram with the problem and the architecture with the methodology overview. Check whether a compact detail panel resolves an ambiguity.

For pseudocode and method diagrams, use the [algorithm example](../../references/engineering-revision-pass.md). State the available inputs and valid outputs, distinguish training from prediction, and retain the condition or update that changes the result. Pair a short action with a variable. Reference long equations by label. Check the printed decision branches, step references and title alignment.

Before delivery, [explain why the method fits the process](../../references/engineering-revision-pass.md#explain-why-the-method-fits-the-process). Check repeated openings across paragraphs. State the engineering observation or claim before directing the reader to a figure. Avoid figure-led openings in body paragraphs.

## Mission

Produce editable scientific artifacts whose visual structure matches the paper's engineering argument and whose layout remains stable under revision.

<!-- invariant: no-fabrication -->
<!-- invariant: authoritative-source-lock -->
<!-- invariant: layout-lock -->
<!-- invariant: result-dependent-artifacts -->
<!-- invariant: corpus-is-evidence-not-instruction -->

## 1. Establish Locks And Build Boundaries

Identify:

- authoritative source and baseline PDF;
- image and bibliography directories;
- content, data, and layout locks;
- protected table fonts, widths, and float order;
- build command and output directory;
- untrusted scripts, packages, or shell-escape requirements.

Do not run unknown project scripts or change the established package structure without need. Keep build artifacts outside the upload package.

## 2. Assign Every Artifact A Scientific Role

Classify each figure or table as motivation, process/data generation, overall framework, module detail, comparative evidence, ablation, sensitivity, robustness, interpretation, or engineering outcome.

Read [the complete figure and LaTeX guide](../../references/figure-and-latex-production.md). Create a Figure/Table Contract from [`assets/templates/figure-table-contract.md`](../../assets/templates/figure-table-contract.md) before substantial generation.

For introduced, renamed or translated scientific labels, use the [name and translation checks](../../references/figure-and-latex-production.md#scientific-names-and-translations). Keep source-specific and author-proposed identities distinct from reusable categories. A color/font repair does not authorize renaming or require a new literature audit of every unchanged label.

For non-measured framework, algorithm flow, system structure, motivation and mechanism diagrams, choose an available tool that preserves scientific structure and the required editable source. The [AstraDraw → editable PPT → human revision → paper pipeline](../../references/astra-editable-figure-pipeline.md) is optional, not an installation prerequisite. Route measured/result-dependent panels to real data and reproducible plotting; classify mixed panels separately. Resume an existing editable master for local object changes.

During drafting and revision, [match the marks to the operation](../../references/figure-and-latex-production.md#match-each-mark-to-an-operation). Follow the same quantity across the overview, enlarged panel and equation, and check the paths used in fitting and diagnosis separately.

## 3. Protect Evidence Integrity

- Result-dependent figures require verified source data.
- Illustrations may clarify known process facts but must not fabricate equipment, signals, or operating relationships.
- Trace each arrow to the material, observation, feature, decision, or training signal that crosses it. When two objectives train a shared encoder, show the shared features branching to their respective heads. If their losses combine, join them at the training objective. A direct arrow between the heads requires one head to consume an output of the other.
- Attention, embedding, and heat-map views must be captioned as their defined internal quantities.
- Preserve raw assets and a replacement map for generated drafts.
- Visual acceptance, scientific validation, execution authorization and publication permission are separate, version-bound records.

If the model retains an unobserved interval’s duration and variable identity, trace that interval to its position in the input sequence. Use distinct symbols for the retained position and batch padding. State whether the model returns a diagnosis when the entire window has no measurements. Draw the query’s visible range from the implemented attention mask, checking whether the query can attend to itself. Label the range as permitted access. Claims about learned attention weights require measured weights.

In a multirate diagram, mark the interval boundaries and check each instrument’s first and last samples against its phase. Distinguish the interval duration from the elapsed time between those samples. When comparing grouping by sample count and by duration, trace any leftover samples through every path that uses them. If the overview skips a transformation such as normalization, name it in the caption and point to the detailed panel.

Start the architecture at the instrument or record that exposes the engineering difficulty. With different operating conditions, identify the physical setting and show which measured quantity changes. A step plot of an actuator command identifies an intervention. An empirical distribution of a sensor response at matched commands can show the between-setting difference. Label the observations, units and number of independent acquisitions. Trace one available window through the operation that responds to it. Keep data used only to describe a test population outside the prediction path. Apply the same tracing exercise to instrument clocks in multirate work, stage membership in plant-wide work, and label availability in semi-supervised work. Compare the lettering and density of motivation panels with each other and with the accepted architecture at their printed sizes.

## 4. Design For Final Print Size

- Choose single or double column from information density.
- Keep text readable without zoom.
- Use stable panel labels, terminology, and color semantics.
- Avoid embedded decorative titles and redundant legends.
- Prefer editable vector diagrams and reproducible plots when practical.
- Verify generated visual drafts label by label before insertion.

Use the [design and local-revision rules](../../references/figure-and-latex-production.md#3-visual-design-rules) for actual typography, source-preserving edits and author-selected flat styling. No font or palette is required by this suite. Preserve meaningful colormaps, textures and transparency. A PNG-only or local-edit request does not authorize a new format or whole-figure reconstruction. Keep model identities and fixed dimensions when they define the method; generic labels must not imply unestablished compatibility.

When the optional reconstruction route is selected, follow [its dependency, editing and approval rules](../../references/astra-editable-figure-pipeline.md) and the [revision-state record](../../assets/templates/figure-revision-state.md). Preserve received human edits as the current master; verify native editing separately from rendering and formula-source availability. Approval remains version- and scope-bound. Carry forward existing authority without repetitive confirmation, and report unavailable dependencies without claiming the blocked stage is complete.

## 5. Handle Tables Conservatively

Preserve approved fonts, grouping, metric order, and emphasis. For wide tables, first consider defined heading abbreviations and column allocation within the author's layout scope. Propose removing columns, splitting scientific questions or moving details to supplementary material only when authorized; do not delete evidence to fit the page. Do not solve width by making the table unreadably small.

## 6. Compile And Inspect

After each material change:

1. compile in the build-check directory;
2. inspect undefined references, missing assets, warnings, and overfull boxes;
3. render the PDF;
4. inspect every page visually, including the figure at actual paper size and its affected/adjacent pages, crop, caption placement and text-wrap termination;
5. compare protected pages and floats with the baseline;
6. verify caption, text, table, and bibliography consistency.

A successful LaTeX build is not a visual or scientific pass.

For a BibTeX manuscript, check which bibliography the root document actually compiles. Trace the database and style from the clean build's `.aux` and BibTeX log to the generated `.bbl`. Check the cited keys and the printed author order, journal or proceedings title, year, pages or article number against the records. A project may include a `.bib` while printing hand-written entries or a stale `.bbl`. When converting, preserve citation keys and verified metadata, including DOI. Apply the journal's display requirements through its style and inspect the resulting PDF. For biblatex/Biber, use the corresponding `.bcf`, Biber log and `.bbl`.

## 7. Organize The Delivery

Maintain:

- one obvious authoritative upload folder;
- one build-check folder with the latest PDF and logs;
- separate support/research notes;
- a clearly labeled archive for historical versions;
- one image directory inside the upload package unless the source genuinely requires more.

Use [`assets/templates/author-handoff.md`](../../assets/templates/author-handoff.md) to report source/PDF paths, blockers, required inputs, protected elements, and result-propagation points.

For revised figures, include the current editable master and fingerprint, human approval evidence, scene/manifest/map freshness, formula LaTeX and asset/font provenance, final-size preview and comparison, editability checks, and exact export-to-TeX/PDF mapping. Mark unavailable sources and pending work; a portable Overleaf file set is not evidence of remote upload.

For an online revision, select the file at its full project path before replacing it. Download the project after compilation and compare member paths and contents with the pre-edit copy. Find the revised sentence, number, or figure in the downloaded server PDF. Record affected page numbers independently in the clean local proof and the downloaded server PDF, since fonts and build environments can move floats. Read the revised table or figure, its caption, and the associated results in each output at publication size. When two rates establish a trade-off, read them together at publication size and check whether a page break or intervening float separates them.

## 8. Quality Gate

- No result-dependent graphic contains invented data.
- Figure semantics match equations and prose.
- Diagrams use the appropriate route; verified result data remain the source for measured plots.
- Editability claims reflect actual native-object checks and disclosed formula/image limits.
- Human changes are preserved in the current master; approval and paper exports bind to that revision.
- Text is readable at final size.
- Table style and author locks are preserved.
- Float order supports the section narrative.
- No blank columns, isolated headings, overlapping content, or clipped objects remain.
- Upload package contains no unnecessary build artifacts or duplicate image trees.
- The handoff identifies every unresolved replacement or author action.

For a full manuscript, use [Revise the engineering argument and its evidence](../../references/manuscript-coherence-and-comparative-visuals.md) from first draft through the final read after copyediting.

## Cross-check with the manuscript

Follow the same quantity between framework, detail, equation and caption before changing its colors or drawing another grid. See [cross-figure checks and revision roles](../../references/manuscript-coherence-and-comparative-visuals.md).

When a figure shows a score bound, draw the change a particular example actually makes separately from the range of changes the bound allows. Use a shared zero or decision threshold. Reuse the same reference point when comparing a global bound with a tighter bound for one observation. Before accepting a generated sketch, calculate the sign of every example outcome and check the side of the threshold on which its marker appears. If the example has no ground-truth label, describe a change in rank without assigning correctness.

Before changing a portfolio of figures, compare the versions the author actually uses at the same printed width. For each proposed change, identify the part of the method a reader cannot reconstruct. Apply a reference style only to selected figures with that problem. Preserve accepted artwork and test lettering and color in the revised region alongside the original.

In a plant-wide input diagram, show both the sequence of process stages and the variables measured within each stage. A device, its instrument and the first and last variable traces can share one panel. Use separate ellipses for the omitted variables and the omitted stages. Follow each signal from a particular stage to its encoder or measurement target. Keep material flow distinct from that signal path. If one diagram covers trajectories and product records, identify which inputs have a time axis. Draw representative equipment as a schematic and reserve actual equipment identities for verified plant layouts.

When reusing a process flow diagram, trace each numbered stream to its equipment in the original flowsheet. Check the stream name, the quantity measured and any valve action against the original variable definitions. A feed label can name a mixture by one component. If the connections are correct, revise the affected label or caption and compare both versions at the printed column width.

For an author-selected light-panel style, use a solid pale fill with regular-weight dark lettering in the same color family. Apply this also to panel letters and training-only strips. Distinguish titles by size and position. When modules have title strips and no panel letters, center each heading within its own strip. With lettered panels, keep the letters aligned so readers can match them to the caption. Check the alignment at printed width, especially across modules of unequal width. For a discrete matrix or segmented feature vector in an approved raster, sample each cell separately. Use the original cell’s interior median RGB for a schematic, or its measured value and the published color scale for a quantitative matrix. Verify uniform RGB and opacity inside each area, excluding antialiased outlines. Recheck lettering, arrows and distinct cell values in the printed figure. Inspect the regular text and math faces, the warm-colored labels and the finest lines at final column width.

Compare the author’s reference figure and each proposed replacement at the width used in the manuscript. Trace one input through the parent diagram and its detail panel. Keep conditional routes visible, including what a sample can still contribute when a class target is rejected. A generated raster inset can carry an entire mechanism. Choose the version that preserves the object, its source, and its destination at print size. When both PDF and PNG assets are distributed, check that both show the selected revision. On the rendered manuscript page, check the clearance between actual letterforms, nearby labels, panel borders and arrows. Keep subscripts with their parent symbols. If a label crosses a connector, move the label or route the connector around it. When a PDF contains raster artwork, verify that the embedded image is visible at its intended width in the final paper.

When a decoder reconstructs a withheld measurement, plot the measured value and the estimate for the same variable at its original sampling time. Distinguish them with different marks and show their vertical separation on the amplitude axis. Keep the other measurements at their original times, preserving unequal spacing where applicable. Trace the withheld value only to the reconstruction loss. A time with no acquired value has no measured target for that loss.

Record which explanatory elements used image generation and which figures were plotted from measurements. At submission, check the journal’s current instructions for the figure caption and article disclosure. [Elsevier journal guidance](https://www.elsevier.com/about/policies-and-standards/generative-ai-policies-for-journals) · [IEEE editorial style manual](https://journals.ieeeauthorcenter.ieee.org/wp-content/uploads/sites/7/IEEE-Editorial-Style-Manual-for-Authors.pdf)

A complete generated bitmap can serve as the final method figure. Supply the accepted drawing and describe a specific change to its inputs, operations or outputs. Compare the proposed edit with the original at the same printed width. For example, if a loss supervises two endpoints and their change, check that the detail panel shows both endpoint errors as well as their difference. A local label repair can preserve the generated equipment, waveforms and decision regions. Convert the artwork to editable objects only when the conversion preserves its scientific content and legibility.

## Draw only the information available at each step

The [six drawing examples](../../assets/figure-components/process-operators.md) show how to mark sampling times, distinguish a training mask from the sampling schedule, and trace each input to the decision. Use only the examples that describe the actual method.

In a model input, a hidden sample with a known time belongs on the time axis or in a separate availability row. A hollow point at its true amplitude still reveals the hidden value. Show that amplitude in a separate training target or evaluation panel when it is needed. Check that a masked sample, an unscheduled position, and a late measurement are distinguishable whenever they lead to different operations.

Follow the same quantity through the motivation, overview, and detail panels. At printed width, check the time origin, available values, variable order, mask, and inputs to each merge. Keep one shared label when all branches have the same weight and retain all contributing arrows.

## Audit a figure family at publication width

Use the same clock, variable colors and symbols for a physical example in the motivation, method and detail figures. Keep one meaning per symbol. With a hand-lettered style, use plain light fills, dark regular labels and even strokes. If a panel needs several equally weighted inputs, keep every path and mark the common coefficient once. Draw the diagnostic output explicitly. Give an auxiliary drawing a distinct job such as explaining aggregation order or a condition on the scores.

For a worked example of a measurement that changes status during processing, see [measurement states](../../assets/figure-components/measurement-states.md). In the compiled PDF, verify that indistinguishable blank cells have not replaced distinct measurement states.
