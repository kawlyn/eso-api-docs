+++
title = "CreateControlFromVirtual"
api_version = "101051"
category = "General"
+++

# CreateControlFromVirtual

Creates a control from a virtual template and attaches it to a parent control.

## Signature

```lua
CreateControlFromVirtual(string controlName, object parent, string virtualName, string optionalSuffix)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| controlName | string | The name of the control to create. |
| parent | object | The parent control to attach the new control to. |
| virtualName | string | The name of the virtual control template to use. |
| optionalSuffix | string | An optional suffix to append to the control name. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| control | object | The created control object. |

## Example

```lua
local control = CreateControlFromVirtual("$(parent)Currency1", self.container, "ZO_MarketCurrencyLabel_Keyboard")
