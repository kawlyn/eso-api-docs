+++
title = "GetAncestor"
api_version = "101051"
category = "General"
+++

# GetAncestor

Returns the ancestor control at the specified index relative to the current control.

## Signature

```lua
GetAncestor(ancestorIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| ancestorIndex | luaindex | The index of the ancestor control to retrieve. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| ancestorControl | object | The ancestor control at the specified index. |

## Example

```lua
local dialog = control:GetAncestor(3)
