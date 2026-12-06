+++
title = "GetMaxInputChars"
api_version = "101051"
category = "General"
+++

# GetMaxInputChars

Returns the maximum number of characters allowed for input in a text edit control.

## Signature

```lua
GetMaxInputChars()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| maxChars | integer | The maximum number of characters allowed for input. |

## Example

```lua
local editControl = GetControl("MyEditBox")
local maxChars = editControl:GetMaxInputChars()
print("Maximum input characters: " .. maxChars)
