+++
title = "GetCraftingInteractionMode"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetCraftingInteractionMode

Returns the current crafting interaction mode of the player.

## Signature

```lua
GetCraftingInteractionMode()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| currentCraftingInteractionMode | [CraftingInteractionMode|#CraftingInteractionMode] | The current crafting interaction mode of the player. |

## Example

```lua
local craftingMode = GetCraftingInteractionMode()
if craftingMode == CRAFTING_INTERACTION_MODE_STANDARD_STATION then
    print("Standard crafting station")
end
