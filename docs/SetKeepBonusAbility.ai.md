+++
title = "SetKeepBonusAbility"
api_version = "101051"
category = "General"
+++

# SetKeepBonusAbility

Sets the keep bonus ability on a tooltip.

## Signature

```lua
SetKeepBonusAbility(*luaindex* _bonusIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bonusIndex | luaindex | The index of the keep bonus. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SkillTooltip:SetKeepBonusAbility(control.index)
