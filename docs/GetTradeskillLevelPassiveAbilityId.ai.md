+++
title = "GetTradeskillLevelPassiveAbilityId"
api_version = "101051"
category = "General"
+++

# GetTradeskillLevelPassiveAbilityId

Returns the ability ID of the passive ability associated with the specified tradeskill level.

## Signature

```lua
GetTradeskillLevelPassiveAbilityId(*[TradeskillType|#TradeskillType]* _tradeskillType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| tradeskillType | TradeskillType | The specific tradeskill type (e.g., Alchemy, Blacksmithing). |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| levelPassiveAbilityId | integer | The integer ID of the passive ability. |

## Example

```lua
local craftingRankAbilityId = GetTradeskillLevelPassiveAbilityId(GetCraftingInteractionType())
local craftingRankAbilityName = GetAbilityName(craftingRankAbilityId)
