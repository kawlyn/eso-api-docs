+++
title = "IsItemLinkPrioritySell"
api_version = "101051"
category = "General"
+++

# IsItemLinkPrioritySell

Determines if the provided item link is a priority sell item.

## Signature

```lua
IsItemLinkPrioritySell(string itemLink)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isPrioritySell | bool | True if the item is a priority sell, false otherwise. |

## Example

```lua
if IsItemLinkPrioritySell(itemLink) then
    -- Handle priority sell logic
end
