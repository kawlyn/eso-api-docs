+++
title = "GetItemLinkItemStyle"
api_version = "101051"
category = "General"
+++

# GetItemLinkItemStyle

Returns the item style ID of the specified item link.

## Signature

```lua
GetItemLinkItemStyle(string itemLink)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to inspect. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| style | integer | The item style ID. |

## Example

```lua
local itemLink = "someItemLinkString"
local itemStyle = GetItemLinkItemStyle(itemLink)
if itemStyle ~= 0 then
    print("Item style ID: " .. itemStyle)
end
