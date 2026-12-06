+++
title = "SetBuybackItem"
api_version = "101051"
category = "General"
+++

# SetBuybackItem

Sets the buyback item for the tooltip to display.

## Signature

```lua
SetBuybackItem(*luaindex* _entryIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| entryIndex | luaindex | The index of the buyback item entry. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
ItemTooltip:SetBuybackItem(inventorySlot.index)
