+++
title = "GetTimedActivityEncodedId"
api_version = "101051"
category = "General"
+++

# GetTimedActivityEncodedId

Retrieves the encoded ID for a timed activity at the specified index.

## Signature

```lua
GetTimedActivityEncodedId(*luaindex* _index_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the timed activity. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| encodedId | id64 | The encoded ID of the timed activity. |

## Example

```lua
local encodedId = GetTimedActivityEncodedId(1)
