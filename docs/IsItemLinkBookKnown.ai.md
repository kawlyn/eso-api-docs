+++
title = "IsItemLinkBookKnown"
api_version = "101051"
category = "General"
+++

# IsItemLinkBookKnown

Determines whether the player knows the book represented by the provided item link.

## Signature

```lua
IsItemLinkBookKnown(string itemLink)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isKnown | bool | True if the book is known, false otherwise. |

## Example

```lua
if IsItemLinkBookKnown(itemLink) then
    print("Book is known")
end
