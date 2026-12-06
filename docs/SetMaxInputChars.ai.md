+++
title = "SetMaxInputChars"
api_version = "101051"
category = "General"
+++

# SetMaxInputChars

Sets the maximum number of characters allowed in an edit box control.

## Signature

```lua
SetMaxInputChars(*integer* _maxChars_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| maxChars | integer | Sets the maximum number of characters allowed in the edit box control. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
control.editBoxControl:SetMaxInputChars(MAX_EMAIL_LENGTH)
