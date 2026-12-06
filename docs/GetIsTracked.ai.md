+++
title = "GetIsTracked"
api_version = "101051"
category = "General"
+++

# GetIsTracked

Checks whether an item of a specific tracked data type is currently being tracked.

## Signature

```lua
GetIsTracked(*[TrackedDataType|#TrackedDataType]* _trackType_, *integer* _param1_, *integer* _param2_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| trackType | TrackedDataType | The type of tracked data to check. |
| param1 | integer | First parameter for the tracked data. |
| param2 | integer | Second parameter for the tracked data. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| tracked | bool | True if the item is tracked, false otherwise. |

## Example

```lua
if GetIsTracked(trackType, arg1, arg2) then
    -- Logic to handle tracked state
end
