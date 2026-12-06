+++
title = "IsItemLinkVisuallyDisabledInVengeance"
api_version = "101051"
category = "General"
+++

# IsItemLinkVisuallyDisabledInVengeance

Checks if an item link is visually disabled when the current campaign is using Vengeance rules.

## Signature

```lua
IsItemLinkVisuallyDisabledInVengeance(string itemLink)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isDisabled | bool | True if the item link is visually disabled in Vengeance, false otherwise. |

## Example

```lua
local itemLink = "someItemLinkString"
if IsItemLinkVisuallyDisabledInVengeance(itemLink) then
    print("Item is not usable in Vengeance")
end
