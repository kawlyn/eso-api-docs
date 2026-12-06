+++
title = "GetItemLinkItemUseType"
api_version = "101051"
category = "General"
+++

# GetItemLinkItemUseType

Returns the use type of an item link, specifically identifying dye stamps.

## Signature

```lua
GetItemLinkItemUseType(string itemLink)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link string to inspect. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| onUseType | [ItemUseType] | The use type of the item. |

## Example

```lua
local onUseType = GetItemLinkItemUseType(itemLink)
if onUseType == ITEM_USE_TYPE_ITEM_DYE_STAMP then
    -- Handle dye stamp logic
end
