+++
title = "GetCursorContentType"
api_version = "101051"
category = "General"
+++

# GetCursorContentType

Returns an integer representing the type of content currently in the cursor.

## Signature

```lua
GetCursorContentType()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| cursorType | integer | An integer representing the type of content currently in the cursor. |

## Example

```lua
local cursorType = GetCursorContentType()
