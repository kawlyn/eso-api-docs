+++
title = "IsItemLinkBook"
api_version = "101051"
category = "General"
+++

# IsItemLinkBook

Determines if the provided item link represents a book.

## Signature

```lua
IsItemLinkBook(string itemLink)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isBook | bool | True if the item link is a book, false otherwise. |

## Example

```lua
if IsItemLinkBook(itemLink) then
    print("This item is a book.")
end
