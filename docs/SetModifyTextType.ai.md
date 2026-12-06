+++
title = "SetModifyTextType"
api_version = "101051"
category = "General"
+++

# SetModifyTextType

Sets the text modification type for a control, such as forcing text to uppercase.

## Signature

```lua
SetModifyTextType(*[ModifyTextType|#ModifyTextType]* _modifyTextType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| modifyTextType | [ModifyTextType|#ModifyTextType] | The text modification type to apply. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
control:SetModifyTextType(MODIFY_TEXT_TYPE_UPPERCASE)
