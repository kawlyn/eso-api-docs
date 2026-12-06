+++
title = "IsItemLinkBookPartOfCollection"
api_version = "101051"
category = "General"
+++

# IsItemLinkBookPartOfCollection

Checks if the specified item link is a book that is part of the player's collection.

## Signature

```lua
IsItemLinkBookPartOfCollection(string itemLink)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isPartOfCollection | bool | True if the book is part of the collection, false otherwise. |

## Example

```lua
if IsItemLinkBookPartOfCollection(itemLink) then
    -- Logic to handle book being in collection
end
