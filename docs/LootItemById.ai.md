+++
title = "LootItemById"
api_version = "101051"
category = "General"
+++

# LootItemById

Loops the item with the specified loot ID.

## Signature

```lua
LootItemById(*integer* _lootId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| lootId | integer | The ID of the loot item to loot. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local lootId = 12345
LootItemById(lootId)
