+++
title = "GetCVar"
api_version = "101051"
category = "General"
+++

# GetCVar

Retrieves the value of a console variable.

## Signature

```lua
GetCVar(*string* _CVarName_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| CVarName | string | The name of the console variable to retrieve. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| value | string | The current value of the console variable. |

## Example

```lua
local currentGamma = GetCVar("GAMMA_ADJUSTMENT")
