+++
title = "ApplyTemplateToControl"
api_version = "101051"
category = "General"
+++

# ApplyTemplateToControl

Applies a virtual template to a control.

## Signature

```lua
ApplyTemplateToControl(object control, string virtualName)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| control | object | The control to apply the template to. |
| virtualName | string | The name of the template to apply. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
ApplyTemplateToControl(control, "ZO_DefaultButton")
