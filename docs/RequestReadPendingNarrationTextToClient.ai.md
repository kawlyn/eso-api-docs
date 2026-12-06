+++
title = "RequestReadPendingNarrationTextToClient"
api_version = "101051"
category = "General"
+++

# RequestReadPendingNarrationTextToClient

Requests the client to read pending text for screen readers based on the specified narration type.

## Signature

```lua
RequestReadPendingNarrationTextToClient(*[ScreenReaderNarrationType|#ScreenReaderNarrationType]* _narrationType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| narrationType | [ScreenReaderNarrationType|#ScreenReaderNarrationType] | The type of narration text to read. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
RequestReadPendingNarrationTextToClient(NARRATION_TYPE_UI_SCREEN)
