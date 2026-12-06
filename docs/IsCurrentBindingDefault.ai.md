+++
title = "IsCurrentBindingDefault"
api_version = "101051"
category = "General"
+++

# IsCurrentBindingDefault

Determines if the specified binding for the given action is the default binding.

## Signature

```lua
IsCurrentBindingDefault(string actionName, luaindex bindingIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| actionName | string | The name of the action. |
| bindingIndex | luaindex | The index of the binding. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isDefault | bool | True if the binding is the default, false otherwise. |

## Example

```lua
local isDefault = IsCurrentBindingDefault(data.actionName, data.bindingIndex)
indicatorLabel:SetHidden(isDefault)
