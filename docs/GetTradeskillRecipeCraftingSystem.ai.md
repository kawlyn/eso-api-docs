+++
title = "GetTradeskillRecipeCraftingSystem"
api_version = "101051"
category = "General"
+++

# GetTradeskillRecipeCraftingSystem

Returns the recipe crafting system identifier for the specified tradeskill type.

## Signature

```lua
GetTradeskillRecipeCraftingSystem(*[TradeskillType|#TradeskillType]* _tradeskillType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| tradeskillType | TradeskillType|#TradeskillType | The specific crafting type to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| recipeCraftingSystem | RecipeCraftingSystem|#RecipeCraftingSystem | The recipe crafting system identifier for the specified tradeskill type. |

## Example

```lua
local recipeCraftingSystem = GetTradeskillRecipeCraftingSystem(CRAFTING_TYPE_ALCHEMY)
