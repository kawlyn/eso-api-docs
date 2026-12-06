+++
title = "GetLoreBookIndicesFromBookId"
api_version = "101051"
category = "General"
+++

# GetLoreBookIndicesFromBookId

Retrieves the category, collection, and book indices for a given lore book ID.

## Signature

```lua
GetLoreBookIndicesFromBookId(*integer* _bookId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bookId | integer | The ID of the lore book. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| categoryIndex | luaindex:nilable | The category index of the book. |
| collectionIndex | luaindex:nilable | The collection index of the book. |
| bookIndex | luaindex:nilable | The book index within the collection. |

## Example

```lua
local categoryIndex, collectionIndex, bookIndex = GetLoreBookIndicesFromBookId(bookId)
ZO_LoreLibrary_ReadBook(categoryIndex, collectionIndex, bookIndex)
