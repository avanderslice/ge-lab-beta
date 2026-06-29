// =============================================================================
// GeoEngineers Lab Paperless System — Local Configuration
// =============================================================================
// NON-SENSITIVE config only. Safe to store in the _Tools/ Teams folder.
//
// DO NOT put the BoreDM API key here — it would be readable by anyone
// with access to this folder. The API key must be retrieved from the
// company password manager and pasted in manually each session — this
// tool does not auto-fill or remember it.
//
// SETUP:
//   1. Fill in your lab name and technician name below
//   2. Save this file as config.js in the _Tools/ folder
//   3. Reload the tool — fields pre-fill automatically
//
// Contact: Aaron Van Derslice  avanderslice@geoengineers.com
// =============================================================================

const CONFIG = {

    // ── Lab identity (pre-fills Generate tab fields) ──────────────────────
    LAB:             "redmond",          // Must match LAB_CONFIGS key exactly (lowercase)
    TECH_NAME:       "A. Van Derslice",  // Pre-fills technician field on Generate tab

    // ── Last-used project (optional convenience — tool still requires manual confirm) ──
    LAST_PROJECT_ID: "",                 // Leave blank; tool fills this in automatically

    // ── BoreDM base URL — currently informational only; not read by the tool ──
    BOREDM_BASE_URL: "https://boredm.com",

};
