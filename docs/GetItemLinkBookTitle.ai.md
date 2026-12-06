+++
title = "GetItemLinkBookTitle"
api_version = "101051"
category = "General"
+++

# GetItemLinkBookTitle

Returns the title of a book contained within the specified item link, or nil if the item is not a book.

## Signature

```lua
GetItemLinkBookTitle(string itemLink)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to check for a book title. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| bookTitle | string:nilable | The title of the book if the item link is a book, otherwise nil. |

## Example

```lua
local itemLink = "some_book_link"
local bookTitle = GetItemLinkBookTitle(itemLink)
if bookTitle then
    print(bookTitle)
end
