+++
title = "DoesBagHaveSpaceForItemLink"
api_version = "101051"
category = "General"
+++

# DoesBagHaveSpaceForItemLink

Checks if the specified bag has enough space to store the item represented by the item link.

## Signature

```lua
DoesBagHaveSpaceForItemLink(*[Bag|#Bag]* _destinationBagId_, *string* _itemLink_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| destinationBagId | [Bag|#Bag] | The bag ID to check for space. |
| itemLink | string | The item link to check for space. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasSpace | bool | True if the bag has space, false otherwise. |

## Example

```lua
local hasSpace = DoesBagHaveSpaceForItemLink(BAG_BACKPACK, selectedData.itemLink)
if hasSpace then
    -- Logic to add item
end
