+++
title = "ChangeAttunementForTrialProgressionTrackByIndex"
api_version = "101051"
category = "General"
+++

# ChangeAttunementForTrialProgressionTrackByIndex

Changes the attunement state of a specific trial progression track.

## Signature

```lua
*luaindex* _trackIndex_
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| trackIndex | luaindex | The index of the trial progression track to change. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local trackIndex = 1
ChangeAttunementForTrialProgressionTrackByIndex(trackIndex)
