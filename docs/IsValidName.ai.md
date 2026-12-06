+++
title = "IsValidName"
api_version = "101051"
category = "General"
+++

# IsValidName

Checks if a provided string is a valid character name.

## Signature

```lua
IsValidName(*string* _name_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name string to validate. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isValid | bool | `true` if the name is valid, `false` otherwise. |

## Example

```lua
local isValid = IsValidName("TestName")
