+++
title = "GetTrackedByIndex"
api_version = "101051"
category = "General"
+++

# GetTrackedByIndex

Retrieves the type and parameters of the tracked item at the specified index.

## Signature

```lua
GetTrackedByIndex(luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the tracked item. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| trackType | [TrackedDataType|#TrackedDataType] | The type of the tracked item. |
| param1 | integer | The first parameter associated with the tracked item. |
| param2 | integer | The second parameter associated with the tracked item. |

## Example

```lua
local numTracked = GetNumTracked()
for i = 1, numTracked do
    local trackType, arg1, arg2 = GetTrackedByIndex(i)
end
