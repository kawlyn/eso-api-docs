+++
title = "DoesItemLinkHaveEnchantCharges"
api_version = "101051"
category = "General"
+++

# DoesItemLinkHaveEnchantCharges

Checks if a provided item link has enchant charges.

## Signature

```lua
DoesItemLinkHaveEnchantCharges(string itemLink)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to check for enchant charges. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasCharges | bool | `true` if the item link has enchant charges, otherwise `false`. |

## Example

```lua
if DoesItemLinkHaveEnchantCharges(itemLink) then
    self:AddEnchantChargeBar(itemLink, forceFullDurability, previewValueToAdd)
end
