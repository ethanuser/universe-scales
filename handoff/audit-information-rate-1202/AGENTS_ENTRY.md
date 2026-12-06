## 2026-12-02 Information Rate follow-up audit (Codex)

- Audited all 58 displays. Revised 16 plaques and 22 structured records, with seven source
  URL updates. All 58 still have Draft descriptions and retain their IDs, names and values.
  The audit distinguishes encoded wire rates, PHY data rates, MAC rates and payload ceilings.
- USB 3.x now points to the USB-IF specification for 128b/132b coding. DVD links directly
  to Apple's manual, Blu-ray specifies BD-R/BD-RE at 1× and the Psyche plaque separates
  the file's 0.58 s transmission time from the signal's 101 s travel time.
- Rebuilt six CC0 image pairs for T1, E1, Bluetooth 1.2, Blu-ray, 100 Gigabit Ethernet
  and PCIe 6.0. T1 puts the F-bit first and 100GBASE-LR4 shows four wavelengths on
  one fiber per direction. Rebuild with `scripts/build_information_rate_images.py`.
- Scoped rebuild, dataset verification, Node and Python suites, image and version checks
  passed. Model lab hit the existing macOS Chromium sandbox limit. See
  `handoff/audit-information-rate-1202/REPORT.md` for the measurement and source ledger.
