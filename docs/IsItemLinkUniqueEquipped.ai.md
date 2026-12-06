+++
title = "IsItemLinkUniqueEquipped"
api_version = "101051"
category = "General"
+++

# IsItemLinkUniqueEquipped

Checks if the item described by the item link is unique and currently equipped.

## Signature

```lua
IsItemLinkUniqueEquipped(string itemLink)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isUniqueEquipped | bool | True if the item is unique and equipped, false otherwise. |

## Example

```lua
local uniqueEquipped = IsItemLinkUniqueEquipped(itemLink)
if uniqueEquipped then
    -- Handle unique equipped item
end
