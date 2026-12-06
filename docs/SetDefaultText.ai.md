+++
title = "SetDefaultText"
api_version = "101051"
category = "General"
+++

# SetDefaultText

Sets the default text displayed in an edit box control.

## Signature

```lua
SetDefaultText(*string* _defaultText_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| defaultText | string | The text to display as the default value in the edit box. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local editBox = CONTROL:GetNamedChild("EditBox")
editBox:SetDefaultText("Enter your email")
