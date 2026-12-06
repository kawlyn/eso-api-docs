+++
title = "CreateControl"
api_version = "101051"
category = "General"
+++

# CreateControl

Creates a new UI control of the specified type and attaches it to a parent control.

## Signature

```lua
CreateControl(string name, object parent, [ControlType|#ControlType] type)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The unique name of the control. |
| parent | object | The parent control to attach the new control to. |
| type | [ControlType|#ControlType] | The type of control to create. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| control | object | The newly created control object. |

## Example

```lua
local myControl = CreateControl("MyControlName", GuiRoot, CT_BUTTON)
