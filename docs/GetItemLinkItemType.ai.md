+++
title = "GetItemLinkItemType"
api_version = "101051"
category = "General"
+++

# GetItemLinkItemType

Returns the item type and specialized item type for a given item link.

## Signature

```lua
GetItemLinkItemType(string itemLink)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to inspect. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| itemType | [ItemType|#ItemType] | The general type of the item. |
| specializedItemType | [SpecializedItemType|#SpecializedItemType] | The specific subtype of the item. |

## Example

```lua
local itemType, specializedItemType = GetItemLinkItemType(itemLink)
if itemType == ITEMTYPE_SIEGE then
    local siegeType = GetItemLinkSiegeType(itemLink)
end
