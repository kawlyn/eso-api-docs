+++
title = "GetName"
api_version = "101051"
category = "General"
+++

# GetName

Retrieves the name of the object.

## Signature

```lua
GetName()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name of the object. |

## Example

```lua
ZO_AppendNarration(narrations, ZO_FormatVerticalSpinnerNarrationText(spinner:GetName(), spinner:GetFormattedValueText()))
