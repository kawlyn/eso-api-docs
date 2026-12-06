+++
title = "IsItemLinkVendorTrash"
api_version = "101051"
category = "General"
+++

# IsItemLinkVendorTrash

Checks if the provided item link represents vendor trash.

## Signature

```lua
IsItemLinkVendorTrash(string itemLink)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isVendorTrash | bool | True if the item link is vendor trash, false otherwise. |

## Example

```lua
local itemLink = "itemLinkString"
if IsItemLinkVendorTrash(itemLink) then
    -- Handle vendor trash
end
