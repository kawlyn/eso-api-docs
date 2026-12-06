+++
title = "SetCVar"
api_version = "101051"
category = "General"
+++

# SetCVar

Sets a user interface variable (CVar) to a specified string value.

## Signature

```lua
SetCVar(string CVarName, string value)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| CVarName | string | The name of the CVar to set. |
| value | string | The string value to assign to the CVar. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SetCVar("UIErrorShowMoreInfo", self.moreInfo and "1" or "0")
