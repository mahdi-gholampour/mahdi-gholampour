# Persian AI Translator Bot

**Scope:** A Python-based Telegram assistant designed to translate text and supported multimedia content into Persian.

## Engineering work
- Implemented asynchronous Telegram message handling.
- Added user access checks, long-message handling and media-group processing.
- Integrated language-model and speech-transcription workflows for supported inputs.
- Included handling for voice messages, video notes and YouTube links.

## Technology
Python · asyncio · Telegram Bot API · AI API integration · Speech-to-text

## Limitations
Some media handling paths require further testing. Credentials, configuration and third-party dependencies must be reviewed before a public code release. This is a development project, not a claim of a continuously available production service.

**Status:** Source archive reviewed; public source release pending.

## Current refactor

A narrower text and audio translation core, environment-based configuration and offline message-splitting tests are maintained in the private repository. Four message-splitting checks passed. Live service integration and original multimedia features remain pending.
