+++
title = "GetControlCreatingSourceName"
api_version = "101051"
category = "General"
+++

# GetControlCreatingSourceName

Retrieves the name of a control creation source based on the provided index.

## Signature

```lua
GetControlCreatingSourceName(luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the control creation source. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| sourceName | string | The name of the control creation source. |

## Example

```lua
local sourceName = GetControlCreatingSourceName(index)
