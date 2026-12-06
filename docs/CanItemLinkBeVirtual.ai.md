+++
title = "CanItemLinkBeVirtual"
api_version = "101051"
category = "General"
+++

# CanItemLinkBeVirtual

Checks if an item link can be made virtual.

## Signature

```lua
CanItemLinkBeVirtual(string itemLink)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| canBeVirtual | bool | True if the item link can be made virtual, false otherwise. |

## Example

```lua
local itemLink = "someItemLink"
if CanItemLinkBeVirtual(itemLink) then
    print("Item can be made virtual")
end
