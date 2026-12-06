+++
title = "DestroyCursor"
api_version = "101051"
category = "General"
+++

# DestroyCursor

Destroys a cursor created by CreateCursor.

## Signature

```lua
DestroyCursor(*integer* _cursorId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| cursorId | integer | The ID of the cursor to destroy. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
if cursorId then
    WINDOW_MANAGER:DestroyCursor(cursorId)
    cursorId = nil
end
