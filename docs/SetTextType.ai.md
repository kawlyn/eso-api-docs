+++
title = "SetTextType"
api_version = "101051"
category = "General"
+++

# SetTextType

Sets the text type for an edit control to define how it handles input.

## Signature

```lua
SetTextType(*[TextType|#TextType]* _textType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| textType | [TextType|#TextType] | The type of text to allow in the edit box. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
editControl:SetTextType(TEXT_TYPE_ALL)
