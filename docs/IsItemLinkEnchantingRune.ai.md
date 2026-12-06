+++
title = "IsItemLinkEnchantingRune"
api_version = "101051"
category = "General"
+++

# IsItemLinkEnchantingRune

Determines if the provided item link represents an enchanting rune.

## Signature

```lua
IsItemLinkEnchantingRune(string itemLink)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link string to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isEnchantingRune | bool | True if the item link is an enchanting rune, false otherwise. |

## Example

```lua
if IsItemLinkEnchantingRune(itemLink) then
    self:LayoutEnchantingRune(itemLink, itemName, extraData)
end
