+++
title = "GetControlAtCursor"
api_version = "101051"
category = "General"
+++

# GetControlAtCursor

Retrieves the control currently under the cursor.

## Signature

```lua
GetControlAtCursor(*integer* _cursorId_, *[HitTestingDesiredHandlers|#HitTestingDesiredHandlers]* _desiredHandlers_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| cursorId | integer | The ID of the cursor to check. |
| desiredHandlers | [HitTestingDesiredHandlers|#HitTestingDesiredHandlers] | The desired hit testing handlers to use. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| controlAtCursor | object | The control currently under the cursor, or nil if none. |

## Example

```lua
local targetControl = WINDOW_MANAGER:GetControlAtCursor(self.cursorId)
if targetControl then
    -- Logic to handle the found control
end
