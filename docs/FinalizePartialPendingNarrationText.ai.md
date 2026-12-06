+++
title = "FinalizePartialPendingNarrationText"
api_version = "101051"
category = "General"
+++

# FinalizePartialPendingNarrationText

Finalizes the partial pending narration text with a specified pause duration between text segments.

## Signature

```lua
FinalizePartialPendingNarrationText(*integer* _pauseBetweenTextMs_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| pauseBetweenTextMs | integer | The time in milliseconds to pause between text segments. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
FinalizePartialPendingNarrationText(pauseTime)
