+++
title = "SetHandler"
api_version = "101051"
category = "General"
+++

# SetHandler

Attaches a function to a control's event handler.

## Signature

```lua
SetHandler(string handlerName, function functionRef, string name, [ControlHandlerOrder|#ControlHandlerOrder] controlHandlerOrder, string targetName)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| handlerName | string | The name of the event to handle (e.g., "OnMouseEnter"). |
| functionRef | function | The function to execute when the event occurs. |
| name | string | The name of the control to attach the handler to. |
| controlHandlerOrder | [ControlHandlerOrder|#ControlHandlerOrder] | The order in which to execute the handler relative to other handlers. |
| targetName | string | The name of the target control. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
self.actionButton:SetHandler("OnMouseEnter", OnActionButtonMouseEnter)
