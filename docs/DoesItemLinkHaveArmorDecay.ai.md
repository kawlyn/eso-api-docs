+++
title = "DoesItemLinkHaveArmorDecay"
api_version = "101051"
category = "General"
+++

# DoesItemLinkHaveArmorDecay

Checks if the provided item link has armor decay.

## Signature

```lua
DoesItemLinkHaveArmorDecay(string itemLink)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasArmorDecay | bool | True if the item link has armor decay, false otherwise. |

## Example

```lua
if DoesItemLinkHaveArmorDecay(itemLink) then
end
