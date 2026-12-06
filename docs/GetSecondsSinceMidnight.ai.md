+++
title = "GetSecondsSinceMidnight"
api_version = "101051"
category = "General"
+++

# GetSecondsSinceMidnight

Returns the number of seconds elapsed since midnight.

## Signature

```lua
GetSecondsSinceMidnight()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| secondsSinceMidnight | integer | The number of seconds elapsed since midnight. |

## Example

```lua
local localTimeSinceMidnight = GetSecondsSinceMidnight()
print("Seconds since midnight: " .. localTimeSinceMidnight)
