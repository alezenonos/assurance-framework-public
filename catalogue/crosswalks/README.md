# Standards crosswalks

**In short:** one file per external standard, listing its items and the framework controls that produce evidence for each. `scripts/export_catalogue.py` adds each control's items to its `mappings` in `catalogue/controls.json` and writes the crosswalks to `catalogue/standards.json` ([schema](../../schemas/standards.schema.json)), so tools can report coverage by standard.

> [!NOTE]
> The mappings are ours and are not endorsed by the standards' authors. A mapped control produces evidence relevant to an item; it does not mean the item is met, and no file here is a compliance or conformance claim. An item with no controls is a known gap, listed on purpose.

Fields of each file:

| Field | Meaning |
|---|---|
| `id` | Stable key, also the taxonomy name in each control's `mappings` |
| `title`, `edition`, `status`, `url`, `licence`, `grade` | The source as pinned: `status` is `final` or `draft`; `grade` as in the [standards watchlist](../../standards/watchlist.yaml) |
| `granularity` | What one item is: a chapter, practice, requirement, risk, characteristic or pillar |
| `groups` | Optional headings that items belong to, such as SAMM's business functions or the CRA's Annex I parts |
| `items` | Each item's `id`, a short `title`, optional `group`, the `controls` mapped to it and an optional `note` |

Mappings stated in the control documents themselves, such as the agent controls' OWASP risk tags, are merged in, so a crosswalk lists every item even where its controls come from elsewhere. The export fails when a file does not match the schema's `standard` definition (quote numeric IDs and editions: YAML reads `1.10` as a number), names an unknown control, repeats an item, group or control, or when a control document tags an item its crosswalk does not list.

## Cloud well-architected frameworks

The [AWS](aws-well-architected.yaml), [Azure](azure-well-architected.yaml) and [Google Cloud](google-cloud-well-architected.yaml) well-architected frameworks are design guidance, not testable standards, so they are mapped at pillar level only: operational excellence, security, reliability, performance, cost and (AWS and Google Cloud) sustainability. Each file also maps the provider's AI guidance by the same pillars: the AWS Machine Learning and Generative AI lenses, Azure's guidance for AI workloads and Google Cloud's AI and ML perspective. Use them to cite framework evidence in a well-architected review you already run. A mapped control is evidence a reviewer can use for the pillar; it does not answer the provider's review questions, and it is no rating or score in the provider's tools. The AI cost pillars map to L4-TOK-20 Token and cost envelope, which budgets model usage per task. Otherwise cost and sustainability are known gaps: the framework does not measure cloud spend or energy use.

Item titles are short names for finding the item in the source. Read the source for the requirement itself. Change a mapping through the [control lifecycle](../../methodology/control-lifecycle.md): a mapping change is a catalogue change and goes in the changelog.
