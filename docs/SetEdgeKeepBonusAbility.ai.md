+++
title = "SetEdgeKeepBonusAbility"
api_version = "101051"
category = "General"
+++

# SetEdgeKeepBonusAbility

Sets the edge keep bonus ability on a tooltip.

## Signature

```lua
SetEdgeKeepBonusAbility(bonusIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bonusIndex | luaindex | The index of the edge keep bonus ability. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SkillTooltip:SetEdgeKeepBonusAbility(control.index)
