+++
title = "GetControlByName"
api_version = "101051"
category = "General"
+++

# GetControlByName

Retrieves a control object by its name and optional suffix.

## Signature

```lua
GetControlByName(*string* _name_, *string* _suffix_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name of the control. |
| suffix | string | The suffix to append to the name. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| ret | object | The control object. |

## Example

```lua
local control = GetControlByName("MyControl", "Suffix")
