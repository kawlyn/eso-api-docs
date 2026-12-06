+++
title = "AddValidCharacter"
api_version = "101051"
category = "General"
+++

# AddValidCharacter

Adds a specific character to the validation rules of an edit control.

## Signature

```lua
AddValidCharacter(*string* _validCharacter_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| validCharacter | string | The character to add to the validation rules of the edit control. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
editControl:AddValidCharacter('\'')
editControl:AddValidCharacter('-')
