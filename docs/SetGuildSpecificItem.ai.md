+++
title = "SetGuildSpecificItem"
api_version = "101051"
category = "Guilds"
+++

# SetGuildSpecificItem

Sets the guild-specific item data for the control.

## Signature

```lua
SetGuildSpecificItem(*luaindex* _guildSpecificItemIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildSpecificItemIndex | luaindex | The index of the guild-specific item slot. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local guildSpecificItemIndex = ZO_Inventory_GetSlotIndex(inventorySlot)
ItemTooltip:SetGuildSpecificItem(guildSpecificItemIndex)
