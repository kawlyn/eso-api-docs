+++
title = "GetHandler"
api_version = "101051"
category = "General"
+++

# GetHandler

Retrieves a handler function attached to a control by its name.

## Signature

```lua
GetHandler(string handlerName, string name)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| handlerName | string | The name of the handler to retrieve. |
| name | string | The control to search for the handler on. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| functionRef | function | The handler function if found, otherwise nil. |

## Example

```lua
local control = WINDOW_MANAGER:GetControl("MyControlName")
local handler = control:GetHandler("OnClicked")
if handler then
    handler(control)
end
