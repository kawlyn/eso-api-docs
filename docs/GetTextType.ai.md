+++
title = "GetTextType"
api_version = "101051"
category = "General"
+++

# GetTextType

Returns the text type of an edit control.

## Signature

```lua
GetTextType()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| textType | [TextType|#TextType] | The text type of the edit control. |

## Example

```lua
local textType = editControl:GetTextType()
if NUMERIC_ONLY_TEXT_TYPES[textType] then
    -- Handle numeric edit box
end
