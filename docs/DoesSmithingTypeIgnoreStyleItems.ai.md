+++
title = "DoesSmithingTypeIgnoreStyleItems"
api_version = "101051"
category = "General"
+++

# DoesSmithingTypeIgnoreStyleItems

Determines whether a specific tradeskill type ignores style items.

## Signature

```lua
DoesSmithingTypeIgnoreStyleItems(*[TradeskillType|#TradeskillType]* _tradeskillType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| tradeskillType | [TradeskillType|#TradeskillType] | The crafting type to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| ignoresStyleItems | bool | True if the tradeskill type ignores style items. |

## Example

```lua
local craftingType = GetCraftingInteractionType()
local ignoresStyleItems = DoesSmithingTypeIgnoreStyleItems(craftingType)
