## 2026-11-18 Length specimen insect models (Codex)

- **Titan Beetle** now uses the published 155 mm male (old value 170 mm). `build_specimen_insect_models.py` reconstructs the dorsal and ventral outlines from Kodrík et al. Figure S1, with approximate body depth and appendage pose. The 155 mm reference follows the body and excludes antennae.
- **Queen Alexandra's Birdwing** uses both CC BY 4.0 photographs of NHMUK013602433. The 260 mm reference is a published large-female wingspan. The photographed specimen itself spans about 21 cm in projection, so its proportions are scaled uniformly to the listed span. The model shows distinct upper and lower markings.
- **Meganeura** stays photo-only. The 700 mm estimate is now sourced to MNHN. Recent wing reconstructions use fragmentary material, and no documented CC0/CC BY whole-animal mesh was found. See `handoff/models-length-1119-titan-beetle/REPORT.md` for candidate sources.
- Both GLBs rebuild byte for byte from URL/SHA-pinned inputs. Source notes live in `content/visualizations/models/sources/`. Length is 239/258, with all display IDs preserved. Both models rendered in the production desktop and phone layouts.
