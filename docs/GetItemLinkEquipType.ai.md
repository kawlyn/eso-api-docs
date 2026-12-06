+++
title = "GetItemLinkEquipType"
api_version = "101051"
category = "General"
+++

# GetItemLinkEquipType

Returns the equip type of the specified item link.

## Signature

```lua
GetItemLinkEquipType(*string* _itemLink_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link string to inspect. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| equipType | [EquipType|#EquipType] | The equip type of the item. |

## Example

```lua
local itemLink = "someItemLinkString"
local equipType = GetItemLinkEquipType(itemLink)
if equipType == EQUIP_TYPE_TWO_HAND then
    print("Item is a two-handed weapon.")
end
