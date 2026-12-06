+++
title = "IsPassword"
api_version = "101051"
category = "General"
+++

# IsPassword

Checks whether an edit box control is currently displaying its text as a password.

## Signature

```lua
IsPassword()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isPassword | bool | True if the edit box is displaying text as a password, otherwise False. |

## Example

```lua
local editBox = GetControl("MyEditBox")
if editBox:IsPassword() then
    print("This is a password field.")
else
    print("This is a normal text field.")
end
