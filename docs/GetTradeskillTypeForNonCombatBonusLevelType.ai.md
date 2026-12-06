+++
title = "GetTradeskillTypeForNonCombatBonusLevelType"
api_version = "101051"
category = "General"
+++

# GetTradeskillTypeForNonCombatBonusLevelType

Returns the tradeskill type associated with the specified non-combat bonus level type.

## Signature

```lua
GetTradeskillTypeForNonCombatBonusLevelType([NonCombatBonusType|#NonCombatBonusType] nonCombatBonusType)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| nonCombatBonusType | [NonCombatBonusType|#NonCombatBonusType] | The non-combat bonus level type to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| tradeskillType | [TradeskillType|#TradeskillType] | The tradeskill type associated with the non-combat bonus level type. |

## Example

```lua
local tradeskillType = GetTradeskillTypeForNonCombatBonusLevelType(NON_COMBAT_BONUS_PROVISIONING_RARITY_LEVEL)
