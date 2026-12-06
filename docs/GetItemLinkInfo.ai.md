+++
title = "GetItemLinkInfo"
api_version = "101051"
category = "General"
+++

# GetItemLinkInfo

Returns information about an item link, including its icon, sell price, usage requirement, equip type, and item style ID.

## Signature

```lua
GetItemLinkInfo(string itemLink)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to inspect. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| icon | string | The icon texture path for the item. |
| sellPrice | integer | The sell price of the item. |
| meetsUsageRequirement | bool | Whether the player meets the usage requirements for the item. |
| equipType | [EquipType|#EquipType] | The equip type of the item. |
| itemStyleId | integer | The ID of the item style. |

## Example

```lua
local icon, sellPrice, meetsUsageRequirement = GetItemLinkInfo(itemLink)
