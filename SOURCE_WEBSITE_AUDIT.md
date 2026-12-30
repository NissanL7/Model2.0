# Source Website Re-Audit — Model2.0

**Audit date:** 30 December 2026  
**Scope:** The ten websites listed in `free_3d_game_asset_websites(1).txt`. This is a website-level review, not blanket approval of every asset on those platforms. Every model or pack still needs its own license, creator, format, and technical checks.

## Executive result

All ten websites remain relevant. No site in the list needs to be removed based on this review. The important corrections are:

- **Fab is a mixed marketplace**, not a free-only library. Its current license options include CC-BY (free) and Fab Standard (free or paid). The Standard License allows commercial use and compatible non-Unreal tools, but prohibits standalone asset redistribution.
- **Quaternius now has a named QAL v1.0 license** (updated 28 August 2026). It allows personal, educational, and commercial use without attribution, but prohibits redistribution/resale of the assets as assets.
- **KayKit's free tiers are pack-specific.** The current free pack listings reviewed identify CC0 terms and common OBJ/FBX/GLTF formats; paid Extra/Source tiers may add content or editable Blender source files.
- **Sketchfab is highly useful but license-sensitive.** Download permissions are set per model. Avoid editorial-only models for ordinary commercial games. Record creator, license, attribution and download date.
- **VRoid Hub is not a blanket-free character library.** Each uploader chooses model-specific permissions for downloading, commercial use, modification, redistribution, and attribution. Check the model's usage settings before downloading and again before a new download.
- **Mixamo's official FAQ still states free access with an Adobe ID and royalty-free use in games**, but that FAQ was last updated 14 September 2021. Treat it as useful guidance, not proof that no terms have changed; retain the current Adobe terms and downloaded file details.
- **Poly Haven and ambientCG remain the strongest permissive sources** in this list for realistic models/materials/HDRIs because their published asset licenses are CC0.
- **Kenney's support page confirms its asset-page content is CC0**, including commercial use without attribution.
- **Poly Pizza is a discovery catalog, not a single-license pack.** Check the exact model's license and attribution conditions.

## Website-by-website audit

| Website | Current role | License / access finding | Recommendation |
|---|---|---|---|
| [Fab](https://www.fab.com/) | Broad marketplace for models, environments, materials, animation, audio, VFX and tools | Mixed free/paid catalog. Current choices include CC-BY (free) and Fab Standard (free or paid). Standard permits commercial use in projects and compatible tools, but not standalone redistribution. | Keep. Filter by free and inspect the exact listing's license, format, engine compatibility and dependencies. |
| [Quaternius](https://quaternius.com/) | Stylized/low-poly 3D packs, characters, creatures, environments and animations | QAL v1.0 (28 Aug 2026): personal, educational and commercial use; no credit required; no standalone resale or redistribution of the assets. | Keep as a high-priority game-ready source. Save a copy/link to the exact QAL version with each imported pack. |
| [KayKit](https://kaylousberg.com/) | Cohesive stylized packs for RPGs, city builders, environments, characters and animation | Reviewed free pack listings identify CC0; OBJ, FBX and GLTF are common. Extra and Source tiers can contain additional assets or Blender source files. | Keep. Prioritize free CC0 packs and record which tier was downloaded; do not assume paid-tier files are included in the free download. |
| [Poly Haven](https://polyhaven.com/) | Realistic scanned/created 3D models, PBR materials and HDRIs | All downloadable assets are CC0; commercial use and redistribution are allowed without attribution. | Top priority for realistic props, vegetation, rocks, materials and lighting. Check scale, polygon count and texture resolution for mobile. |
| [Sketchfab](https://sketchfab.com/features/free-3d-models) | Large community 3D model catalog with downloadable models | Each model has its own license. Creative Commons variants have different conditions; editorial assets are not for ordinary commercial/promotional use. Sketchfab's Standard marketplace license also restricts standalone redistribution. | Keep, but mark as **per-model legal review required**. Prefer CC0 or CC-BY where suitable; maintain attribution records for CC-BY. |
| [Kenney](https://kenney.nl/assets) | Consistent game-ready packs, low-poly models, UI, 2D, audio | Kenney support states all assets on its asset pages are CC0, including commercial use, with no attribution required. | Top priority for coherent, lightweight game kits. Keep the original pack license file with imported assets. |
| [Poly Pizza](https://poly.pizza/) | Curated low-poly model discovery for games, AR/VR and web | Catalog contains Creative Commons and public-domain models; there is no single blanket license for all models. | Keep for low-poly fillers and prototypes. Verify each model's license/attribution before importing. |
| [ambientCG](https://ambientcg.com/) | PBR materials, textures, HDRIs and selected models | Official documentation says all downloadable assets are CC0 and may be included as raw files in games, including commercial projects. | Top priority for surface materials and HDRIs. Download only required maps/resolutions and optimize them for the target platform. |
| [VRoid Hub](https://hub.vroid.com/) | Anime-style humanoid/VRM character discovery and sharing | The uploader sets permissions for download, commercial use (individual/corporate), modification, redistribution, avatar use and credit. Third-party rights may add restrictions. | Keep for anime characters, but **never bulk-import without checking each model's usage conditions**. Save the settings shown at download time. |
| [Mixamo](https://www.mixamo.com/) | Humanoid auto-rigging and animation library | Adobe's FAQ says it is free with an Adobe ID and permits royalty-free use in personal, commercial and non-profit projects including games. The FAQ was last updated 14 Sep 2021. Auto-rigging/animation is for bipedal humanoids. | Keep as a character-animation utility, not a general 3D model library. Test skeletons, retargeting, root motion and animation loops; recheck Adobe terms. |

## Recommended priority for Model2.0

1. **Kenney / Poly Haven / ambientCG** — best low-friction starting points because their published asset licenses are CC0.
2. **Quaternius / KayKit** — strong stylized, coherent game-ready packs; respect QAL or the exact KayKit pack license.
3. **Fab** — broad catalog; filter and verify the specific listing.
4. **Sketchfab / Poly Pizza** — useful discovery sources, but per-model license checks are mandatory.
5. **VRoid Hub / Mixamo** — specialist character and animation sources; verify permissions and technical compatibility per character.

## Technical intake checklist

Before an asset is accepted into the repository:

- [ ] Capture the exact asset/pack page URL, title, creator and download date.
- [ ] Save the license file or a dated copy/link to the applicable license.
- [ ] Confirm commercial use, modification, attribution, redistribution and AI-training restrictions separately.
- [ ] Confirm the actual download is available without a paid tier or hidden subscription.
- [ ] Record formats (GLB/GLTF, FBX, OBJ, VRM, BLEND), dependencies and target-engine compatibility.
- [ ] Inspect geometry, normals, UVs, materials, texture maps, scale, pivots, skeleton and animation clips.
- [ ] Generate a preview from the actual downloaded model file; do not substitute pack art or AI-generated images for an individual model preview.
- [ ] Optimize textures, materials, polygon count, collisions and LODs for the target platform.
- [ ] Add per-asset metadata and preserve original creator/source/license information.

## Official license and policy references

- Fab EULA: https://www.fab.com/eula
- Fab license types: https://dev.epicgames.com/documentation/fab/licenses-and-pricing-in-fab
- Quaternius Asset License: https://quaternius.com/license
- Poly Haven license: https://polyhaven.com/license
- ambientCG license: https://docs.ambientcg.com/license/
- Kenney support / CC0 statement: https://kenney.nl/support
- Sketchfab license agreement: https://sketchfab.com/licenses
- Sketchfab Terms of Use (effective 27 October 2026): https://sketchfab.com/terms
- VRoid Hub terms and per-model permissions: https://hub.vroid.com/terms
- Adobe Mixamo FAQ (last updated 14 September 2021): https://helpx.adobe.com/creative-cloud/faq/mixamo-faq.html
- KayKit creator packs: https://kaylousberg.com/

## Scope note

This source list primarily covers asset libraries and production utilities. It is **not** a directory of AI text-to-3D generators. A model-generation service would need a separate review of free-tier export limits, ownership/licensing of generated outputs, commercial permissions, file formats, privacy and age requirements before being added.
