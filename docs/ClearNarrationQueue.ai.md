+++
title = "ClearNarrationQueue"
api_version = "101051"
category = "General"
+++

# ClearNarrationQueue

Clears the queue of in-progress screen reader narration for a specified type.

## Signature

```lua
ClearNarrationQueue(*[ScreenReaderNarrationType|#ScreenReaderNarrationType]* _narrationType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| narrationType | ScreenReaderNarrationType | The type of narration queue to clear. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
ClearNarrationQueue(NARRATION_TYPE_HUD)
