+++
title = "GetNonCombatBonusLevelTypeForTradeskillType"
api_version = "101051"
category = "General"
+++

# GetNonCombatBonusLevelTypeForTradeskillType

Returns the non-combat bonus level type for a given tradeskill.

## Signature

```lua
GetNonCombatBonusLevelTypeForTradeskillType(*[TradeskillType|#TradeskillType]* _tradeskillType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| tradeskillType | TradeskillType | The tradeskill type to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| nonCombatBonusType | NonCombatBonusType | The non-combat bonus level type associated with the tradeskill. |

## Example

```lua
local tradeskill = TRADERSKILL_TYPE_ALCHEMY
local level = GetNonCombatBonus(GetNonCombatBonusLevelTypeForTradeskillType(tradeskill))
