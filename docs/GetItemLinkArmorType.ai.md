+++
title = "GetItemLinkArmorType"
api_version = "101051"
category = "General"
+++

# GetItemLinkArmorType

Returns the armor type of the specified item link.

## Signature

```lua
GetItemLinkArmorType(string itemLink)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link string to inspect. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| armorType | ArmorType | The armor type of the item. |

## Example

```lua
local armorType = GetItemLinkArmorType(itemLink)
if armorType ~= ARMORTYPE_NONE then
    d("Armor type is: " .. armorType)
end
