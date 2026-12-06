+++
title = "IsItemLinkContainer"
api_version = "101051"
category = "General"
+++

# IsItemLinkContainer

Checks if the specified item link represents a container item.

## Signature

```lua
IsItemLinkContainer(itemLink)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| itemIsContainer | bool | `true` if the item link is a container, `false` otherwise. |

## Example

```lua
if IsItemLinkContainer(itemLink) then
    print("Item is a container")
end
