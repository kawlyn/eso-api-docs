+++
title = "IsItemLinkCrafted"
api_version = "101051"
category = "General"
+++

# IsItemLinkCrafted

Determines if the provided item link is a crafted item.

## Signature

```lua
IsItemLinkCrafted(string itemLink)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link string to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isCrafted | bool | True if the item link is crafted, false otherwise. |

## Example

```lua
if IsItemLinkCrafted(itemLink) then
    print("Item is crafted")
end
