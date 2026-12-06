+++
title = "GetTrackedIsAssisted"
api_version = "101051"
category = "General"
+++

# GetTrackedIsAssisted

Checks whether a tracked item is currently assisted.

## Signature

```lua
GetTrackedIsAssisted(*[TrackedDataType|#TrackedDataType]* _trackType_, *integer* _param1_, *integer* _param2_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| trackType | [TrackedDataType|#TrackedDataType] | The type of tracked item. |
| param1 | integer | The first identifier for the tracked item. |
| param2 | integer | The second identifier for the tracked item. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| assisted | bool | True if the tracked item is assisted, false otherwise. |

## Example

```lua
local trackType, arg1, arg2 = GetTrackedByIndex(1)
if GetTrackedIsAssisted(trackType, arg1, arg2) then
    -- The tracked item is assisted
end
