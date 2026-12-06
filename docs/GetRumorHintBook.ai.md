+++
title = "GetRumorHintBook"
api_version = "101051"
category = "General"
+++

# GetRumorHintBook

Returns the book ID for a specific hint index of a pending rumor.

## Signature

```lua
GetRumorHintBook(integer pendingRumorId, luaindex hintIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| pendingRumorId | integer | The ID of the pending rumor. |
| hintIndex | luaindex | The index of the hint to retrieve the book for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| bookId | integer | The ID of the book associated with the hint. |

## Example

```lua
local bookId = GetRumorHintBook(rumorId, hintIndex)
