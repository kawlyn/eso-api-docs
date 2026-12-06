+++
title = "BuyGuildSpecificItem"
api_version = "101051"
category = "Guilds"
+++

# BuyGuildSpecificItem

Initiates the purchase of a specific item from a guild store.

## Signature

```lua
BuyGuildSpecificItem(luaindex slotIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| slotIndex | luaindex | The index of the item to purchase. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
BuyGuildSpecificItem(dialog.guildSpecificItemIndex)
