+++
title = "SetVirtualKeyboardType"
api_version = "101051"
category = "General"
+++

# SetVirtualKeyboardType

Sets the type of virtual keyboard displayed on mobile devices for the edit box.

## Signature

```lua
SetVirtualKeyboardType(*[VirtualKeyboardType|#VirtualKeyboardType]* _keyboardType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| keyboardType | [VirtualKeyboardType|#VirtualKeyboardType] | Determines the type of virtual keyboard displayed on mobile devices for the edit box. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
if isEmailBox == true then
    edit:SetVirtualKeyboardType(VIRTUAL_KEYBOARD_TYPE_EMAIL)
else
    edit:SetVirtualKeyboardType(VIRTUAL_KEYBOARD_TYPE_DEFAULT)
end
