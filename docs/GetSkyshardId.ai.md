+++
title = "GetSkyshardId"
api_version = "101051"
category = "General"
+++

# GetSkyshardId

Returns the ID of a skyshard based on its index.

## Signature

```lua
GetSkyshardId(luaindex skyshardIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| skyshardIndex | luaindex | The index of the skyshard. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| skyshardId | integer | The ID of the skyshard. |

## Example

```lua
local id = GetSkyshardId(1)
