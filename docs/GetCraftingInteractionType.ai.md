+++
title = "GetCraftingInteractionType"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetCraftingInteractionType

Returns the type of crafting interaction the player is currently engaged in.

## Signature

```lua
GetCraftingInteractionType()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| currentCraftingInteractionType | [TradeskillType|#TradeskillType] | The current crafting interaction type. |

## Example

```lua
local craftingType = GetCraftingInteractionType()
