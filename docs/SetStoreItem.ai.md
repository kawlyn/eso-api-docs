+++
title = "SetStoreItem"
api_version = "101051"
category = "General"
+++

# SetStoreItem

Sets the store item data for a tooltip.

## Signature

```lua
SetStoreItem(luaindex entryIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| entryIndex | luaindex | The index of the store item entry. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
ItemTooltip:SetStoreItem(inventorySlot.index)
