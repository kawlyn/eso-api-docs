+++
title = "ClearCursor"
api_version = "101051"
category = "General"
+++

# ClearCursor

Clears the current cursor.

## Signature

```lua
function ClearCursor(): bool
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| clearedSomething | bool | Indicates whether the cursor was cleared. |

## Example

```lua
local wasCleared = ClearCursor()
if wasCleared then
    print("Cursor was cleared.")
else
    print("Cursor was not cleared.")
end
