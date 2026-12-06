+++
title = "SetTracked"
api_version = "101051"
category = "General"
+++

# SetTracked

Sets the tracking state for a specific data type and parameters, returning success.

## Signature

```lua
SetTracked(*[TrackedDataType|#TrackedDataType]* _trackType_, *bool* _tracked_, *integer* _param1_, *integer* _param2_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| trackType | [TrackedDataType|#TrackedDataType] | None |
| tracked | bool | None |
| param1 | integer | None |
| param2 | integer | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| success | bool | None |

## Example

```lua
SetTracked(trackType, true, arg1, arg2)
