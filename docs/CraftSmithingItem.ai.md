+++
title = "CraftSmithingItem"
api_version = "101051"
category = "General"
+++

# CraftSmithingItem

Initiates the crafting process for a smithing item using the specified pattern, material, style, and trait.

## Signature

```lua
CraftSmithingItem(luaindex patternIndex, luaindex materialIndex, integer materialQuantity, integer itemStyleId, luaindex traitIndex, bool useUniversalStyleItem, integer numIterations)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| patternIndex | luaindex | The index of the selected crafting pattern. |
| materialIndex | luaindex | The index of the selected material. |
| materialQuantity | integer | The quantity of material to use. |
| itemStyleId | integer | The ID of the item style to apply. |
| traitIndex | luaindex | The index of the trait to apply. |
| useUniversalStyleItem | bool | Whether to use a universal style item. |
| numIterations | integer | The number of iterations to perform. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
CraftSmithingItem(unpack(dialog.data.craftingParams))
