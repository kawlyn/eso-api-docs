+++
title = "GetTimeToShadowyConnectionsResetInSeconds"
api_version = "101051"
category = "General"
+++

# GetTimeToShadowyConnectionsResetInSeconds

Returns the time remaining in seconds until the Shadowy Connections feature resets.

## Signature

```lua
GetTimeToShadowyConnectionsResetInSeconds()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| timeRemaining | integer | The time remaining in seconds until the Shadowy Connections feature resets. |

## Example

```lua
local timeRemaining = GetTimeToShadowyConnectionsResetInSeconds()

if timeRemaining == 0 then
    -- Handle reset logic
end
