+++
title = "GetNonCombatBonus"
api_version = "101051"
category = "General"
+++

# GetNonCombatBonus

Retrieves the value of a specific non-combat bonus type, such as crafting levels or perk status.

## Signature

```lua
GetNonCombatBonus([NonCombatBonusType|#NonCombatBonusType] nonCombatBonus)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| nonCombatBonus | NonCombatBonusType | The type of non-combat bonus to retrieve. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| bonusValue | integer | The value of the requested non-combat bonus. |

## Example

```lua
local craftingLevel = GetNonCombatBonus(NON_COMBAT_BONUS_BLACKSMITHING_LEVEL)
