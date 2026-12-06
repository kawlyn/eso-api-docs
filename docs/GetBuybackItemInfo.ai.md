+++
title = "GetBuybackItemInfo"
api_version = "101051"
category = "General"
+++

# GetBuybackItemInfo

Retrieves information about a specific item in the player's buyback list.

## Signature

```lua
GetBuybackItemInfo(entryIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| entryIndex | luaindex | The index of the buyback item entry. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| icon | textureName | The icon texture of the item. |
| name | string | The name of the item. |
| stack | integer | The stack count of the item. |
| price | integer | The price of the item. |
| functionalQuality | [ItemQuality|#ItemQuality] | The functional quality of the item. |
| meetsRequirementsToEquip | bool | Whether the item meets the requirements to equip. |
| displayQuality | [ItemDisplayQuality|#ItemDisplayQuality] | The display quality of the item. |

## Example

```lua
local icon, name, stack, price, functionalQuality, meetsRequirementsToEquip, displayQuality = GetBuybackItemInfo(entryIndex)
