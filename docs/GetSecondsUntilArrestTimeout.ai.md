+++
title = "GetSecondsUntilArrestTimeout"
api_version = "101051"
category = "General"
+++

# GetSecondsUntilArrestTimeout

Returns the number of seconds remaining until the arrest timeout expires.

## Signature

```lua
GetSecondsUntilArrestTimeout()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | No parameters |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| secondsUntilArrestTimeout | integer | The number of seconds remaining until the arrest timeout expires. |

## Example

```lua
local seconds = GetSecondsUntilArrestTimeout()
