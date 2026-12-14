# NovelBook-Extensions

Mirror of the encoded (MaHoa) NovelBook extension bucket
`uri410/NovelBook_Extend_MaHoa` on Hugging Face.

- `Extensions/truyenchu/`, `Extensions/truyentranh/`, `Extensions/engineTTS/`
  (online TTS extensions), `Extensions/moduleext/` — encoded extension files.
- `ext.json`, `tts.json`, `manifest.json`, `Extensions/*.json` — catalogs.
- TTS model files (44 encoded files, ~5.25 GB) are in the
  [mahoa-models-v1 release](../../releases/tag/mahoa-models-v1) as assets;
  see `release-assets.json` for the path → asset mapping with SHA-256.
- `mahoa-files.json` lists every mirrored file with its size;
  `.github/workflows/sync-mahoa.yml` re-runs the mirror.
