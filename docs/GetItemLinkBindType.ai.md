+++
title = "GetItemLinkBindType"
api_version = "101051"
category = "General"
+++

# GetItemLinkBindType

Returns the bind type of the specified item link.

## Signature

```lua
GetItemLinkBindType(string itemLink)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link string to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| bindType | BindType | The bind type of the item link. |

## Example

```lua
local itemLink = "someItemLinkString"
local bindType = GetItemLinkBindType(itemLink)
if bindType == BIND_TYPE_ON_PICKUP_BACKPACK then
    -- Handle bound item
end
