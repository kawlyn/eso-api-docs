+++
title = "GetItemLinkFinalEnchantId"
api_version = "101051"
category = "General"
+++

# GetItemLinkFinalEnchantId

Returns the enchantment ID from a given item link string.

## Signature

```lua
GetItemLinkFinalEnchantId(string itemLink)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link string to parse. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| enchantId | integer | The enchantment ID. |

## Example

```lua
local enchantId = GetItemLinkFinalEnchantId(itemLink)
