+++
title = "SetLootItem"
api_version = "101051"
category = "General"
+++

# SetLootItem

Sets the loot item data for the specified tooltip.

## Signature

```lua
SetLootItem(*integer* _lootId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| lootId | integer | The ID of the loot item to display. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
ItemTooltip:SetLootItem(entry.lootId)
