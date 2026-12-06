+++
title = "GetSmithingGuaranteedImprovementItemAmount"
api_version = "101051"
category = "General"
+++

# GetSmithingGuaranteedImprovementItemAmount

Returns the number of improvement items required for a guaranteed improvement based on the specified crafting skill type and improvement item index.

## Signature

```lua
GetSmithingGuaranteedImprovementItemAmount(*[TradeskillType|#TradeskillType]* _craftingSkillType_, *luaindex* _improvementItemIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| craftingSkillType | TradeskillType | The type of crafting activity. |
| improvementItemIndex | luaindex | The index of the improvement item to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numImprovementItemsRequired | integer | The number of improvement items required. |

## Example

```lua
local reagentsRequired = GetSmithingGuaranteedImprovementItemAmount(tradeskillType, quality)
