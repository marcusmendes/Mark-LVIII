# SDK notes — replicated / `voice_…` IDs (fase 2)

Validated against **google-genai** 3.x (`google.genai.types`).

## Live connect: catalog `voice_…` IDs

| Branch | Condition | `VoiceConfig` shape |
|--------|-----------|---------------------|
| Prebuilt | id does not start with `voice_` | `prebuilt_voice_config=PrebuiltVoiceConfig(voice_name=id)` |
| Replicated / tier catalog | `id.startswith("voice_")` | `voice=id` (`voice` = *speaker identifier for synthesis*) |

References:

- Types: `VoiceConfig.voice`, `VoiceConfig.prebuilt_voice_config` in the installed SDK.
- App helper: `main.build_live_voice_config(voice_id)`.

## Not used by JARVIS

`VoiceConfig.replicated_voice_config` (`ReplicatedVoiceConfig`) is for **inline** voice cloning (WAV sample + consent audio), not for persistent `voice_…` IDs returned by the Voices API. JARVIS does not upload samples in-app (see design non-goals).

## Manual verification (tier 3)

1. Account with tier-3 / replicated voice access.
2. Ensure `core.live_voices.list_live_voices` returns an entry whose `id` starts with `voice_`.
3. Select it in ⚙ customise (dynamic voice combo — `dynamic-voice-catalog-ui`).
4. Confirm Live session connects and `build_live_voice_config` used the `voice=` branch (log or debugger).

## Connect errors without tier 3

`main._is_replicated_voice_connect_error` + fallback restores `DEFAULT_VOICE` prebuilt and logs a tier message (see `JarvisLive.run` connect loop).