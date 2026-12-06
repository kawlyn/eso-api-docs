+++
title = "IsItemLinkConsumable"
api_version = "101051"
category = "General"
+++

# IsItemLinkConsumable

Checks if the provided item link is a consumable item.

## Signature

```lua
IsItemLinkConsumable(*string* _itemLink_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isConsumable | bool | True if the item link is consumable, otherwise false. |

## Example

```lua
if IsItemLinkConsumable(itemLink) then
    print("Item is consumable")
end
