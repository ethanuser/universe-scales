# Brightness audit: 2026-11-27

## Scope and method

Edited eight existing rows in `dataset/raw/legacy_yaml/brightness.yaml` and added eight English plaques in `content/descriptions/brightness/`. Names, row order, and name-derived item IDs were preserved. No shared config, generated export, image, or model was changed; no rebuild or commit was made.

Luminance is cd/m². Illuminance in lux and luminous intensity in candela are not interchangeable with it. The Moonless Night value is the only converted quantity in this pass: Patat's measured Paranal zenith sky average is 21.6 Johnson V mag/arcsec² (296 measurements). Applying the conventional visual-luminance relation gives approximately `10^((12.58 - 21.6)/2.5) = 2.47e-4 cd/m²`, rounded to `0.00025`. This convention is not spectrum-neutral: the conversion depends on the sky spectral power distribution and photopic/scotopic adaptation, as Crumey discusses. It is therefore labeled a band- and site-specific reference, not a universal night-sky measurement.

## Value ledger

| Item | Old → new (cd/m²) | Evidence and source |
|---|---:|---|
| Moonless Night | `1e-4` → `0.00025` | Patat (2003), Paranal dark-time V-band mean, 21.6 mag/arcsec² and N=296; conventional conversion as described above. [Study](https://arxiv.org/abs/astro-ph/0301115); [conversion analysis](https://arxiv.org/abs/2002.01494). |
| Full Moon | `0.25` → `5150` | Schmidt's absolutely calibrated photometer measured a 4,900–5,400 cd/m² mean across the lunar disk near full phase on 11 Jan 2009; catalog value is the range midpoint. The event was unusually bright, not typical. [Study PDF](https://www.spaceweather.com/swpod2009/13jan09/Perigee_moon_2009_01_11.pdf). |
| LED Screen | `300` → `600` | Apple 2026 Studio Display, manufacturer-rated 600 nits (1 nit = 1 cd/m²). [Apple specifications](https://www.apple.com/studio-display/specs/). |
| Sun | `1.6e9` → `1.6e9` | Value retained; source replaced with the Isaac Newton Group of Telescopes' stated solar-disk luminance near Earth's surface under clean-atmosphere conditions. This is luminance, distinct from its associated direct illuminance. [ING La Palma sky-brightness reference](https://www.ing.iac.es/Astronomy/observing/conditions/skybr/skybr.html). |
| Movie Screen | `50` → `48` | DCI projector compliance procedure: peak white at screen center, full-white test pattern, measured with a spectroradiometer; 48 cd/m². [DCI compliance procedure](https://ctp.dcimovies.com/0b5699a0b76a57547576565b89fd052467c8ac20/ctp.html). |
| Smartphone Max Boost | `1200` → `2000` | Apple iPhone 16 Pro, manufacturer-specified outdoor peak brightness; distinct from 1,000-nit typical maximum. [Apple specifications](https://support.apple.com/en-us/121031). |
| Emergency Exit Sign | `10` → `500` | Eaton GuideLed 7.5.2 datasheet: minimum 500 cd/m² on the white face in bright ambient conditions on mains operation, citing DIN 4844-1 and ISO 3864-1. This is a named product/standard condition, not a jurisdiction-neutral legal rule. [Eaton datasheet](https://www.eaton.com/content/dam/eaton/products/safety-security-emergency-communications/emergency-lighting/self-contained/guideled/english/eaton-emergency-lighting-self-contained-exit-guideled-cgline-plus-datasheet-en-uk.pdf). |
| Laptop Screen | `250` → `1000` | Apple 14-inch MacBook Pro M6 (2026), up to 1,000 nits SDR outdoors; Apple conditions the display figures on temperatures below 25 °C. [Apple specifications](https://support.apple.com/en-us/148300). |

## Unresolved and intentionally unchanged

- `Office Lighting` (500), `Operating Room Field` (60,000), and `Sunny Day`/`Overcast Day`/`Snow Reflection` remain suspect because these labels or inherited values may describe illuminance in lux. No conversion to surface luminance is justified without the surface, reflectance, and geometry.
- `Traffic Signal Lens` and `Runway Signal Lens` remain unchanged because the source type may be luminous intensity in candela; conversion requires emitting area and angular distribution.
- `Blue Sky Zenith`, `White Paper in Sun`, `Paper by Window`, `Fluorescent Light`, and the generalized `Room Lighting` lack a specified measured patch or emitting surface and condition. Their values remain unsupported pending a compatible luminance measurement.
- `Sirius` and the supernova / magnetar / gamma-ray entries are not treated as directly measured surface luminances in this pass. Apparent magnitude or transient flux does not determine luminance without angular-size/emission geometry. Their existing values and source rows are preserved.
- No row was deleted, hidden, renamed, or reordered. No asset rename was needed.

## Verification

Ruby's YAML parser successfully loaded all 39 records; the eight revised rows have the expected values and URLs. `git diff --check` passed. The item-name sequence remains unchanged from `HEAD`.
