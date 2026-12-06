+++
title = "SetTrialProgressionPassive"
api_version = "101051"
category = "General"
+++

# SetTrialProgressionPassive

Sets the tooltip content for a trial progression passive ability.

## Signature

```lua
SetTrialProgressionPassive(luaindex trackIndex, luaindex passiveIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| trackIndex | luaindex | The index of the trial track. |
| passiveIndex | luaindex | The index of the passive ability. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
AbilityTooltip:SetTrialProgressionPassive(control.trackIndex, control.perkIndex)
