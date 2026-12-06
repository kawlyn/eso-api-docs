+++
title = "GetNamedChild"
api_version = "101051"
category = "General"
+++

# GetNamedChild

Retrieves a child control with the specified name from the control.

## Signature

```lua
GetNamedChild(*string* _childName_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| childName | string | The name of the child control to retrieve. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| returnedControl | object | The child control with the specified name, or nil if not found. |

## Example

```lua
local icon = control:GetNamedChild("Icon")
local title = control:GetNamedChild("Title")
