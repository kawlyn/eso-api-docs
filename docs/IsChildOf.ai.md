+++
title = "IsChildOf"
api_version = "101051"
category = "General"
+++

# IsChildOf

Checks if a control is a child of another control.

## Signature

```lua
IsChildOf(*object* _desiredParent_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| desiredParent | object | The parent control to check against. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isChild | bool | True if the control is a child of the desired parent, otherwise false. |

## Example

```lua
local mouseOverControl = WINDOW_MANAGER:GetMouseOverControl()
if mouseOverControl and not mouseOverControl:IsHidden() and mouseOverControl:IsChildOf(self) then
    -- Handle the child control
end
