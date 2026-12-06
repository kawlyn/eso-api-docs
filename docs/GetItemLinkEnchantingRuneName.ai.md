+++
title = "GetItemLinkEnchantingRuneName"
api_version = "101051"
category = "General"
+++

# GetItemLinkEnchantingRuneName

Retrieves the name and known status of an enchanting rune from an item link.

## Signature

```lua
GetItemLinkEnchantingRuneName(string itemLink)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link of the enchanting rune. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| known | bool:nilable | True if the rune is known, nil if unknown. |
| name | string:nilable | The name of the enchanting rune. |

## Example

```lua
local known, name = GetItemLinkEnchantingRuneName(itemLink)
if known ~= nil then
    -- Handle known rune
end
