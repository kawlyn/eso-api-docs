+++
title = "GetIconForPassiveInTrialProgressionTrackByIndex"
api_version = "101051"
category = "General"
+++

# GetIconForPassiveInTrialProgressionTrackByIndex

Retrieves the texture name for a specific passive ability icon within a trial progression track based on the provided indices.

## Signature

```lua
GetIconForPassiveInTrialProgressionTrackByIndex(*luaindex* _trackIndex_, *luaindex* _passiveIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| trackIndex | luaindex | None |
| passiveIndex | luaindex | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| icon | textureName | None |

## Example

```lua
local icon = GetIconForPassiveInTrialProgressionTrackByIndex(1, 0)
