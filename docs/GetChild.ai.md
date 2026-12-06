+++
title = "GetChild"
api_version = "101051"
category = "General"
+++

# GetChild

Retrieves a child control from a parent control based on its index.

## Signature

```lua
GetChild(*luaindex* _childIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| childIndex | luaindex | The index of the child control to retrieve. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| childControl | object | The child control at the specified index. |

## Example

```lua
local child = parentControl:GetChild(1)
